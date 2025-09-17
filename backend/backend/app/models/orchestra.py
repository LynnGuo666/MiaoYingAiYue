from sqlalchemy import Column, String, Integer, Enum, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from app.models.base import BaseModel

class SkillLevel(PyEnum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"

class OrchestraMember(BaseModel):
    __tablename__ = "orchestra_members"

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    instrument = Column(String(100), nullable=False)
    skill_level = Column(Enum(SkillLevel), default=SkillLevel.BEGINNER)
    join_date = Column(DateTime(timezone=True), server_default="now()")
    is_active = Column(Boolean, default=True)
    position = Column(String(100), nullable=True)

    # Relationships
    user = relationship("User", back_populates="orchestra_member")
    session_participants = relationship("SessionParticipant", back_populates="orchestra_member")