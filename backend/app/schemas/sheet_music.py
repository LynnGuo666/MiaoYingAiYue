from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class SheetMusicBase(BaseModel):
    title: str
    composer: Optional[str] = None
    description: Optional[str] = None
    tempo: Optional[int] = None
    key_signature: Optional[str] = None
    time_signature: Optional[str] = None
    difficulty: int = 1
    is_public: bool = True

class SheetMusicCreate(SheetMusicBase):
    pass

class SheetMusicUpdate(BaseModel):
    title: Optional[str] = None
    composer: Optional[str] = None
    description: Optional[str] = None
    tempo: Optional[int] = None
    key_signature: Optional[str] = None
    time_signature: Optional[str] = None
    difficulty: Optional[int] = None
    is_public: Optional[bool] = None

class SheetMusicResponse(SheetMusicBase):
    id: int
    midi_file_url: Optional[str] = None
    pdf_file_url: Optional[str] = None
    duration: Optional[float] = None
    created_by: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class MidiTrackResponse(BaseModel):
    id: int
    track_number: int
    instrument_name: str
    track_name: Optional[str] = None
    note_count: int

    class Config:
        from_attributes = True

class InstrumentRequirementBase(BaseModel):
    instrument_name: str
    min_players: int = 1
    max_players: int = 1
    difficulty: int = 1
    is_optional: bool = False

class InstrumentRequirementCreate(InstrumentRequirementBase):
    sheet_music_id: int

class InstrumentRequirementResponse(InstrumentRequirementBase):
    id: int
    sheet_music_id: int

    class Config:
        from_attributes = True