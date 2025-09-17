from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.performance import SessionStatus

class PerformanceSessionBase(BaseModel):
    sheet_music_id: int
    scheduled_time: datetime
    tempo_multiplier: float = 1.0
    max_participants: int = 50

class PerformanceSessionCreate(PerformanceSessionBase):
    pass

class PerformanceSessionUpdate(BaseModel):
    scheduled_time: Optional[datetime] = None
    tempo_multiplier: Optional[float] = None
    max_participants: Optional[int] = None
    status: Optional[SessionStatus] = None

class PerformanceSessionResponse(PerformanceSessionBase):
    id: int
    conductor_id: int
    actual_start_time: Optional[datetime] = None
    actual_end_time: Optional[datetime] = None
    status: SessionStatus
    is_recording: bool
    recording_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True

class SessionParticipantBase(BaseModel):
    instrument: str
    is_ready: bool = False

class SessionParticipantCreate(SessionParticipantBase):
    session_id: int

class SessionParticipantResponse(SessionParticipantBase):
    id: int
    session_id: int
    user_id: int
    connection_status: str
    last_ping_time: Optional[datetime] = None
    latency_ms: Optional[int] = None
    join_time: datetime

    class Config:
        from_attributes = True