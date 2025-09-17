from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
import os
import uuid
from app.database import get_db
from app.models import User, SheetMusic, MidiTrack, InstrumentRequirement
from app.schemas import (
    SheetMusicCreate, SheetMusicResponse, SheetMusicUpdate,
    MidiTrackResponse, InstrumentRequirementCreate, InstrumentRequirementResponse
)
from app.utils import get_current_active_user, midi_processor
from app.config import settings

router = APIRouter(prefix="/sheet-music", tags=["sheet music"])

def get_file_path(file_type: str, file_id: str) -> str:
    """获取文件保存路径"""
    if file_type == "midi":
        return os.path.join(settings.upload_dir, "midi", f"{file_id}.mid")
    elif file_type == "pdf":
        return os.path.join(settings.upload_dir, "pdf", f"{file_id}.pdf")
    else:
        raise ValueError(f"Unsupported file type: {file_type}")

@router.post("/", response_model=SheetMusicResponse)
async def create_sheet_music(
    title: str = Form(...),
    composer: Optional[str] = Form(None),
    description: Optional[str] = Form(None),
    tempo: Optional[int] = Form(None),
    key_signature: Optional[str] = Form(None),
    time_signature: Optional[str] = Form(None),
    difficulty: int = Form(1),
    is_public: bool = Form(True),
    midi_file: Optional[UploadFile] = File(None),
    pdf_file: Optional[UploadFile] = File(None),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # 创建乐谱记录
    sheet_music = SheetMusic(
        title=title,
        composer=composer,
        description=description,
        tempo=tempo,
        key_signature=key_signature,
        time_signature=time_signature,
        difficulty=difficulty,
        is_public=is_public,
        created_by=current_user.id
    )

    db.add(sheet_music)
    db.commit()
    db.refresh(sheet_music)

    # 处理MIDI文件
    if midi_file:
        try:
            midi_file_id = str(uuid.uuid4())
            midi_file_path = get_file_path("midi", midi_file_id)

            # 处理MIDI文件
            midi_result = await midi_processor.process_midi_file(midi_file, midi_file_path)
            sheet_music.midi_file_url = f"/api/files/midi/{midi_file_id}"

            # 更新乐谱信息
            if midi_result["info"]["duration"] > 0:
                sheet_music.duration = midi_result["info"]["duration"]
            if midi_result["info"]["tempo"] > 0:
                sheet_music.tempo = midi_result["info"]["tempo"]

            # 创建MIDI音轨记录
            for track_data in midi_result["tracks"]:
                midi_track = MidiTrack(
                    sheet_music_id=sheet_music.id,
                    track_number=track_data["track_number"],
                    instrument_name=track_data["instrument_name"],
                    track_name=track_data["track_name"],
                    start_tick=track_data["start_tick"],
                    end_tick=track_data["end_tick"],
                    note_count=track_data["note_count"]
                )
                db.add(midi_track)

        except Exception as e:
            db.delete(sheet_music)
            db.commit()
            raise HTTPException(status_code=400, detail=f"MIDI file processing failed: {str(e)}")

    # 处理PDF文件
    if pdf_file:
        pdf_file_id = str(uuid.uuid4())
        pdf_file_path = get_file_path("pdf", pdf_file_id)

        # 验证文件类型
        if not pdf_file.filename.lower().endswith('.pdf'):
            db.delete(sheet_music)
            db.commit()
            raise HTTPException(status_code=400, detail="Only PDF files are supported")

        # 保存文件
        with open(pdf_file_path, "wb") as buffer:
            content = await pdf_file.read()
            buffer.write(content)

        sheet_music.pdf_file_url = f"/api/files/pdf/{pdf_file_id}"

    db.commit()
    db.refresh(sheet_music)

    return sheet_music

@router.get("/", response_model=List[SheetMusicResponse])
async def read_sheet_music(
    skip: int = 0,
    limit: int = 100,
    is_public: Optional[bool] = None,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(SheetMusic)

    # 如果不是管理员，只能查看公开的或自己创建的乐谱
    if current_user.role.value != "admin":
        query = query.filter(
            (SheetMusic.is_public == True) | (SheetMusic.created_by == current_user.id)
        )

    if is_public is not None:
        query = query.filter(SheetMusic.is_public == is_public)

    sheet_music_list = query.offset(skip).limit(limit).all()
    return sheet_music_list

@router.get("/{sheet_music_id}", response_model=SheetMusicResponse)
async def read_sheet_music_detail(
    sheet_music_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    sheet_music = db.query(SheetMusic).filter(SheetMusic.id == sheet_music_id).first()

    if sheet_music is None:
        raise HTTPException(status_code=404, detail="Sheet music not found")

    # 检查访问权限
    if not sheet_music.is_public and sheet_music.created_by != current_user.id:
        if current_user.role.value != "admin":
            raise HTTPException(status_code=403, detail="Access denied")

    return sheet_music

@router.put("/{sheet_music_id}", response_model=SheetMusicResponse)
async def update_sheet_music(
    sheet_music_id: int,
    sheet_music_update: SheetMusicUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    sheet_music = db.query(SheetMusic).filter(SheetMusic.id == sheet_music_id).first()

    if sheet_music is None:
        raise HTTPException(status_code=404, detail="Sheet music not found")

    # 只有创建者或管理员可以更新
    if sheet_music.created_by != current_user.id and current_user.role.value != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    # 更新字段
    for field, value in sheet_music_update.dict(exclude_unset=True).items():
        setattr(sheet_music, field, value)

    db.commit()
    db.refresh(sheet_music)

    return sheet_music

@router.delete("/{sheet_music_id}")
async def delete_sheet_music(
    sheet_music_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    sheet_music = db.query(SheetMusic).filter(SheetMusic.id == sheet_music_id).first()

    if sheet_music is None:
        raise HTTPException(status_code=404, detail="Sheet music not found")

    # 只有创建者或管理员可以删除
    if sheet_music.created_by != current_user.id and current_user.role.value != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    # 删除相关文件
    if sheet_music.midi_file_url:
        file_id = sheet_music.midi_file_url.split("/")[-1].split(".")[0]
        midi_file_path = get_file_path("midi", file_id)
        if os.path.exists(midi_file_path):
            os.remove(midi_file_path)

    if sheet_music.pdf_file_url:
        file_id = sheet_music.pdf_file_url.split("/")[-1].split(".")[0]
        pdf_file_path = get_file_path("pdf", file_id)
        if os.path.exists(pdf_file_path):
            os.remove(pdf_file_path)

    db.delete(sheet_music)
    db.commit()

    return {"message": "Sheet music deleted successfully"}

@router.get("/{sheet_music_id}/tracks", response_model=List[MidiTrackResponse])
async def get_sheet_music_tracks(
    sheet_music_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    sheet_music = db.query(SheetMusic).filter(SheetMusic.id == sheet_music_id).first()

    if sheet_music is None:
        raise HTTPException(status_code=404, detail="Sheet music not found")

    # 检查访问权限
    if not sheet_music.is_public and sheet_music.created_by != current_user.id:
        if current_user.role.value != "admin":
            raise HTTPException(status_code=403, detail="Access denied")

    tracks = db.query(MidiTrack).filter(MidiTrack.sheet_music_id == sheet_music_id).all()
    return tracks

@router.post("/{sheet_music_id}/instruments", response_model=InstrumentRequirementResponse)
async def create_instrument_requirement(
    sheet_music_id: int,
    requirement: InstrumentRequirementCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    sheet_music = db.query(SheetMusic).filter(SheetMusic.id == sheet_music_id).first()

    if sheet_music is None:
        raise HTTPException(status_code=404, detail="Sheet music not found")

    # 只有创建者或管理员可以添加乐器需求
    if sheet_music.created_by != current_user.id and current_user.role.value != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    instrument_req = InstrumentRequirement(
        sheet_music_id=sheet_music_id,
        instrument_name=requirement.instrument_name,
        min_players=requirement.min_players,
        max_players=requirement.max_players,
        difficulty=requirement.difficulty,
        is_optional=requirement.is_optional
    )

    db.add(instrument_req)
    db.commit()
    db.refresh(instrument_req)

    return instrument_req