from fastapi import APIRouter, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from typing import Optional
import os
from app.config import settings

router = APIRouter(prefix="/files", tags=["files"])

@router.get("/midi/{file_id}")
async def get_midi_file(file_id: str):
    """获取MIDI文件"""
    file_path = os.path.join(settings.upload_dir, "midi", f"{file_id}.mid")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return FileResponse(
        path=file_path,
        media_type="audio/midi",
        filename=f"{file_id}.mid"
    )

@router.get("/pdf/{file_id}")
async def get_pdf_file(file_id: str):
    """获取PDF文件"""
    file_path = os.path.join(settings.upload_dir, "pdf", f"{file_id}.pdf")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")

    return FileResponse(
        path=file_path,
        media_type="application/pdf",
        filename=f"{file_id}.pdf"
    )