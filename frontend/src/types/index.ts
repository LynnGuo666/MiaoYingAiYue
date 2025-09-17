export interface User {
  id: number;
  username: string;
  email: string;
  role: 'admin' | 'conductor' | 'player' | 'guest';
  is_active: boolean;
  avatar_url?: string;
  bio?: string;
  minecraft_uuid?: string;
  last_login?: string;
  created_at: string;
}

export interface SheetMusic {
  id: number;
  title: string;
  composer?: string;
  description?: string;
  midi_file_url?: string;
  pdf_file_url?: string;
  duration?: number;
  tempo?: number;
  key_signature?: string;
  time_signature?: string;
  difficulty: number;
  is_public: boolean;
  created_by: number;
  created_at: string;
  updated_at?: string;
}

export interface MidiTrack {
  id: number;
  track_number: number;
  instrument_name: string;
  track_name?: string;
  note_count: number;
}

export interface InstrumentRequirement {
  id: number;
  sheet_music_id: number;
  instrument_name: string;
  min_players: number;
  max_players: number;
  difficulty: number;
  is_optional: boolean;
}

export interface PerformanceSession {
  id: number;
  sheet_music_id: number;
  conductor_id: number;
  scheduled_time: string;
  actual_start_time?: string;
  actual_end_time?: string;
  status: 'scheduled' | 'preparing' | 'live' | 'paused' | 'ended' | 'cancelled';
  tempo_multiplier: number;
  max_participants: number;
  is_recording: boolean;
  recording_url?: string;
  created_at: string;
}

export interface SessionParticipant {
  id: number;
  session_id: number;
  user_id: number;
  instrument: string;
  connection_status: string;
  last_ping_time?: string;
  latency_ms?: number;
  is_ready: boolean;
  join_time: string;
}

export interface TimeData {
  timestamp_ms: number;
  iso_time: string;
  chinese_time: string;
  offset_ms: number;
}

export interface LoginCredentials {
  username: string;
  password: string;
}

export interface RegisterData {
  username: string;
  email: string;
  password: string;
  minecraft_uuid?: string;
}