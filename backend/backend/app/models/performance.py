from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from app.models.base import BaseModel

class SessionStatus(PyEnum):
    SCHEDULED = "scheduled"
    PREPARING = "preparing"
    LIVE = "live"
    PAUSED = "paused"
    ENDED = "ended"
    CANCELLED = "cancelled"

class PerformanceSession(BaseModel):
    __tablename__ = "performance_sessions"

    sheet_music_id = Column(Integer, ForeignKey("sheet_music.id"), nullable=False)
    conductor_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    scheduled_time = Column(DateTime(timezone=True), nullable=False)
    actual_start_time = Column(DateTime(timezone=True), nullable=True)
    actual_end_time = Column(DateTime(timezone=True), nullable=True)
    status = Column(Enum(SessionStatus), default=SessionStatus.SCHEDULED)
    tempo_multiplier = Column(Float, default=1.0)
    max_participants = Column(Integer, default=50)
    is_recording = Column(Boolean, default=False)
    recording_url = Column(String(500), nullable=True)

    # Relationships
    sheet_music = relationship("SheetMusic", back_populates="sessions")
    conductor = relationship("User")
    participants = relationship("SessionParticipant", back_populates="session")

class SessionParticipant(BaseModel):
    __tablename__ = "session_participants"

    session_id = Column(Integer, ForeignKey("performance_sessions.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    orchestra_member_id = Column(Integer, ForeignKey("orchestra_members.id"), nullable=True)
    instrument = Column(String(100), nullable=False)
    connection_status = Column(String(20), default="disconnected")  # connected, disconnected, error
    last_ping_time = Column(DateTime(timezone=True), nullable=True)
    latency_ms = Column(Integer, nullable=True)
    is_ready = Column(Boolean, default=False)
    join_time = Column(DateTime(timezone=True), server_default="now()")

    # Relationships
    session = relationship("PerformanceSession", back_populates="participants")
    user = relationship("User", back_populates="session_participants")
    orchestra_member = relationship("OrchestraMember", back_populates="session_participants")