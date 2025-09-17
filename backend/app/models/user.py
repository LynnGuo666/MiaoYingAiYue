from sqlalchemy import Column, String, Boolean, DateTime, Text, Enum
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum
from app.models.base import BaseModel
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserRole(PyEnum):
    ADMIN = "admin"
    CONDUCTOR = "conductor"
    PLAYER = "player"
    GUEST = "guest"

class User(BaseModel):
    __tablename__ = "users"

    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    minecraft_uuid = Column(String(36), unique=True, nullable=True)
    role = Column(Enum(UserRole), default=UserRole.GUEST)
    is_active = Column(Boolean, default=True)
    avatar_url = Column(String(255), nullable=True)
    bio = Column(Text, nullable=True)
    last_login = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    sheet_music = relationship("SheetMusic", back_populates="creator")
    orchestra_member = relationship("OrchestraMember", back_populates="user", uselist=False)
    session_participants = relationship("SessionParticipant", back_populates="user")

    def verify_password(self, plain_password: str) -> bool:
        return pwd_context.verify(plain_password, self.password_hash)

    @staticmethod
    def get_password_hash(password: str) -> str:
        return pwd_context.hash(password)

    def set_password(self, password: str):
        self.password_hash = self.get_password_hash(password)