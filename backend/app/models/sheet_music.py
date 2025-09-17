from sqlalchemy import Column, String, Integer, Float, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.models.base import BaseModel

class SheetMusic(BaseModel):
    __tablename__ = "sheet_music"

    title = Column(String(200), nullable=False, index=True)
    composer = Column(String(100), nullable=True)
    description = Column(Text, nullable=True)
    midi_file_url = Column(String(500), nullable=True)
    pdf_file_url = Column(String(500), nullable=True)
    duration = Column(Float, nullable=True)  # in seconds
    tempo = Column(Integer, nullable=True)   # BPM
    key_signature = Column(String(10), nullable=True)
    time_signature = Column(String(10), nullable=True)
    difficulty = Column(Integer, default=1)  # 1-5
    is_public = Column(Boolean, default=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Relationships
    creator = relationship("User", back_populates="sheet_music")
    tracks = relationship("MidiTrack", back_populates="sheet_music")
    instrument_requirements = relationship("InstrumentRequirement", back_populates="sheet_music")
    sessions = relationship("PerformanceSession", back_populates="sheet_music")

class MidiTrack(BaseModel):
    __tablename__ = "midi_tracks"

    sheet_music_id = Column(Integer, ForeignKey("sheet_music.id"), nullable=False)
    track_number = Column(Integer, nullable=False)
    instrument_name = Column(String(100), nullable=False)
    track_name = Column(String(200), nullable=True)
    start_tick = Column(Integer, default=0)
    end_tick = Column(Integer, nullable=True)
    note_count = Column(Integer, default=0)

    # Relationships
    sheet_music = relationship("SheetMusic", back_populates="tracks")

class InstrumentRequirement(BaseModel):
    __tablename__ = "instrument_requirements"

    sheet_music_id = Column(Integer, ForeignKey("sheet_music.id"), nullable=False)
    instrument_name = Column(String(100), nullable=False)
    min_players = Column(Integer, default=1)
    max_players = Column(Integer, default=1)
    difficulty = Column(Integer, default=1)
    is_optional = Column(Boolean, default=False)

    # Relationships
    sheet_music = relationship("SheetMusic", back_populates="instrument_requirements")