from fastapi import APIRouter, Depends, HTTPException, status, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from typing import List, Dict, Optional
import json
import asyncio
from datetime import datetime, timedelta
from app.database import get_db
from app.models import User, PerformanceSession, SessionParticipant, SessionStatus, SheetMusic
from app.schemas import (
    PerformanceSessionCreate, PerformanceSessionResponse, PerformanceSessionUpdate,
    SessionParticipantCreate, SessionParticipantResponse
)
from app.utils import get_current_active_user, time_sync_service

router = APIRouter(prefix="/performance", tags=["performance"])

class PerformanceManager:
    def __init__(self):
        self.active_sessions: Dict[int, List[WebSocket]] = {}
        self.session_data: Dict[int, Dict] = {}

    async def join_session(self, session_id: int, websocket: WebSocket):
        if session_id not in self.active_sessions:
            self.active_sessions[session_id] = []
        self.active_sessions[session_id].append(websocket)

    async def leave_session(self, session_id: int, websocket: WebSocket):
        if session_id in self.active_sessions:
            self.active_sessions[session_id].remove(websocket)
            if not self.active_sessions[session_id]:
                del self.active_sessions[session_id]

    async def broadcast_to_session(self, session_id: int, message: dict):
        if session_id in self.active_sessions:
            for connection in self.active_sessions[session_id]:
                try:
                    await connection.send_text(json.dumps(message))
                except:
                    # 连接可能已断开
                    pass

performance_manager = PerformanceManager()

@router.post("/sessions", response_model=PerformanceSessionResponse)
async def create_performance_session(
    session: PerformanceSessionCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # 验证乐谱存在
    sheet_music = db.query(SheetMusic).filter(SheetMusic.id == session.sheet_music_id).first()
    if not sheet_music:
        raise HTTPException(status_code=404, detail="Sheet music not found")

    # 创建演奏会话
    performance_session = PerformanceSession(
        sheet_music_id=session.sheet_music_id,
        conductor_id=current_user.id,
        scheduled_time=session.scheduled_time,
        tempo_multiplier=session.tempo_multiplier,
        max_participants=session.max_participants
    )

    db.add(performance_session)
    db.commit()
    db.refresh(performance_session)

    return performance_session

@router.get("/sessions", response_model=List[PerformanceSessionResponse])
async def get_performance_sessions(
    skip: int = 0,
    limit: int = 100,
    status: Optional[SessionStatus] = None,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(PerformanceSession)

    if status:
        query = query.filter(PerformanceSession.status == status)

    sessions = query.offset(skip).limit(limit).all()
    return sessions

@router.get("/sessions/{session_id}", response_model=PerformanceSessionResponse)
async def get_performance_session(
    session_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    session = db.query(PerformanceSession).filter(PerformanceSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Performance session not found")

    return session

@router.put("/sessions/{session_id}", response_model=PerformanceSessionResponse)
async def update_performance_session(
    session_id: int,
    session_update: PerformanceSessionUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    session = db.query(PerformanceSession).filter(PerformanceSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Performance session not found")

    # 只有指挥者或管理员可以更新会话
    if session.conductor_id != current_user.id and current_user.role.value != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    # 更新字段
    for field, value in session_update.dict(exclude_unset=True).items():
        setattr(session, field, value)

    db.commit()
    db.refresh(session)

    return session

@router.post("/sessions/{session_id}/start")
async def start_performance_session(
    session_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    session = db.query(PerformanceSession).filter(PerformanceSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Performance session not found")

    # 只有指挥者或管理员可以开始会话
    if session.conductor_id != current_user.id and current_user.role.value != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    session.status = SessionStatus.LIVE
    session.actual_start_time = datetime.utcnow()

    db.commit()

    # 广播开始信号
    await performance_manager.broadcast_to_session(session_id, {
        "type": "session_started",
        "session_id": session_id,
        "start_time": session.actual_start_time.isoformat(),
        "server_time": time_sync_service.get_performance_time()
    })

    return {"message": "Performance session started"}

@router.post("/sessions/{session_id}/stop")
async def stop_performance_session(
    session_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    session = db.query(PerformanceSession).filter(PerformanceSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Performance session not found")

    # 只有指挥者或管理员可以停止会话
    if session.conductor_id != current_user.id and current_user.role.value != "admin":
        raise HTTPException(status_code=403, detail="Access denied")

    session.status = SessionStatus.ENDED
    session.actual_end_time = datetime.utcnow()

    db.commit()

    # 广播停止信号
    await performance_manager.broadcast_to_session(session_id, {
        "type": "session_stopped",
        "session_id": session_id,
        "end_time": session.actual_end_time.isoformat()
    })

    return {"message": "Performance session stopped"}

@router.post("/sessions/{session_id}/join", response_model=SessionParticipantResponse)
async def join_performance_session(
    session_id: int,
    participant: SessionParticipantCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    session = db.query(PerformanceSession).filter(PerformanceSession.id == session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Performance session not found")

    # 检查是否已经加入
    existing_participant = db.query(SessionParticipant).filter(
        SessionParticipant.session_id == session_id,
        SessionParticipant.user_id == current_user.id
    ).first()

    if existing_participant:
        raise HTTPException(status_code=400, detail="Already joined this session")

    # 检查人数限制
    participant_count = db.query(SessionParticipant).filter(
        SessionParticipant.session_id == session_id
    ).count()

    if participant_count >= session.max_participants:
        raise HTTPException(status_code=400, detail="Session is full")

    # 创建参与者记录
    session_participant = SessionParticipant(
        session_id=session_id,
        user_id=current_user.id,
        instrument=participant.instrument,
        is_ready=participant.is_ready
    )

    db.add(session_participant)
    db.commit()
    db.refresh(session_participant)

    return session_participant

@router.websocket("/sessions/{session_id}/ws")
async def performance_websocket(
    session_id: int,
    websocket: WebSocket,
    db: Session = Depends(get_db)
):
    await websocket.accept()
    await performance_manager.join_session(session_id, websocket)

    try:
        while True:
            # 发送时间同步信息
            time_data = time_sync_service.get_performance_time()
            await websocket.send_text(json.dumps({
                "type": "time_sync",
                "data": time_data
            }))

            await asyncio.sleep(0.1)  # 每100ms发送一次

    except WebSocketDisconnect:
        await performance_manager.leave_session(session_id, websocket)