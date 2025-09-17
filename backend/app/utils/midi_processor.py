import mido
import os
from typing import List, Dict, Optional
from fastapi import UploadFile, HTTPException
from app.config import settings

class MidiProcessor:
    def __init__(self):
        self.supported_formats = ['.mid', '.midi']

    def validate_midi_file(self, file: UploadFile) -> bool:
        """验证MIDI文件格式"""
        if not file.filename:
            return False

        file_ext = os.path.splitext(file.filename)[1].lower()
        return file_ext in self.supported_formats

    async def process_midi_file(self, file: UploadFile, file_path: str) -> Dict:
        """处理MIDI文件并提取信息"""
        if not self.validate_midi_file(file):
            raise HTTPException(status_code=400, detail="Invalid MIDI file format")

        try:
            # 保存文件
            with open(file_path, "wb") as buffer:
                content = await file.read()
                buffer.write(content)

            # 解析MIDI文件
            midi_data = mido.MidiFile(file_path)

            # 提取基本信息
            info = self._extract_midi_info(midi_data)

            # 提取音轨信息
            tracks = self._extract_track_info(midi_data)

            return {
                "info": info,
                "tracks": tracks,
                "file_size": len(content)
            }

        except Exception as e:
            # 如果处理失败，删除文件
            if os.path.exists(file_path):
                os.remove(file_path)
            raise HTTPException(status_code=500, detail=f"MIDI processing failed: {str(e)}")

    def _extract_midi_info(self, midi_data: mido.MidiFile) -> Dict:
        """提取MIDI文件基本信息"""
        info = {
            "duration": 0,
            "tempo": 120,
            "ticks_per_beat": midi_data.ticks_per_beat,
            "track_count": len(midi_data.tracks)
        }

        # 计算总时长和获取速度信息
        total_duration = 0
        for track in midi_data.tracks:
            track_time = 0
            for msg in track:
                track_time += msg.time
                if msg.type == 'set_tempo':
                    info["tempo"] = mido.bpm2tempo(msg.tempo)
            total_duration = max(total_duration, track_time)

        # 转换为秒
        if info["tempo"] > 0:
            info["duration"] = total_duration / info["tempo"] * 60

        return info

    def _extract_track_info(self, midi_data: mido.MidiFile) -> List[Dict]:
        """提取音轨信息"""
        tracks = []

        for i, track in enumerate(midi_data.tracks):
            track_info = {
                "track_number": i,
                "track_name": f"Track {i}",
                "instrument_name": "Unknown",
                "note_count": 0,
                "start_tick": 0,
                "end_tick": 0
            }

            note_count = 0
            has_notes = False

            for msg in track:
                if msg.type == 'track_name':
                    track_info["track_name"] = msg.name
                elif msg.type == 'program_change':
                    track_info["instrument_name"] = self._get_instrument_name(msg.program)
                elif msg.type == 'note_on' and msg.velocity > 0:
                    note_count += 1
                    has_notes = True

            track_info["note_count"] = note_count

            if has_notes:
                tracks.append(track_info)

        return tracks

    def _get_instrument_name(self, program: int) -> str:
        """根据MIDI程序号获取乐器名称"""
        instrument_names = [
            "Acoustic Grand Piano", "Bright Acoustic Piano", "Electric Grand Piano",
            "Honky-tonk Piano", "Electric Piano 1", "Electric Piano 2", "Harpsichord",
            "Clavi", "Celesta", "Glockenspiel", "Music Box", "Vibraphone", "Marimba",
            "Xylophone", "Tubular Bells", "Dulcimer", "Drawbar Organ", "Percussive Organ",
            "Rock Organ", "Church Organ", "Reed Organ", "Accordion", "Harmonica",
            "Tango Accordion", "Acoustic Guitar (nylon)", "Acoustic Guitar (steel)",
            "Electric Guitar (jazz)", "Electric Guitar (clean)", "Electric Guitar (muted)",
            "Overdriven Guitar", "Distortion Guitar", "Guitar harmonics", "Acoustic Bass",
            "Electric Bass (finger)", "Electric Bass (pick)", "Fretless Bass", "Slap Bass 1",
            "Slap Bass 2", "Synth Bass 1", "Synth Bass 2", "Violin", "Viola", "Cello",
            "Contrabass", "Tremolo Strings", "Pizzicato Strings", "Orchestral Harp",
            "Timpani", "String Ensemble 1", "String Ensemble 2", "SynthStrings 1",
            "SynthStrings 2", "Choir Aahs", "Voice Oohs", "Synth Voice", "Orchestra Hit",
            "Trumpet", "Trombone", "Tuba", "Muted Trumpet", "French Horn", "Brass Section",
            "SynthBrass 1", "SynthBrass 2", "Soprano Sax", "Alto Sax", "Tenor Sax",
            "Baritone Sax", "Oboe", "English Horn", "Bassoon", "Clarinet", "Piccolo",
            "Flute", "Recorder", "Pan Flute", "Blown Bottle", "Shakuhachi", "Whistle",
            "Ocarina", "Lead 1 (square)", "Lead 2 (sawtooth)", "Lead 3 (calliope)",
            "Lead 4 (chiff)", "Lead 5 (charang)", "Lead 6 (voice)", "Lead 7 (fifths)",
            "Lead 8 (bass + lead)", "Pad 1 (new age)", "Pad 2 (warm)", "Pad 3 (polysynth)",
            "Pad 4 (choir)", "Pad 5 (bowed)", "Pad 6 (metallic)", "Pad 7 (halo)",
            "Pad 8 (sweep)", "FX 1 (rain)", "FX 2 (soundtrack)", "FX 3 (crystal)",
            "FX 4 (atmosphere)", "FX 5 (brightness)", "FX 6 (goblins)", "FX 7 (echoes)",
            "FX 8 (sci-fi)", "Sitar", "Banjo", "Shamisen", "Koto", "Kalimba", "Bagpipe",
            "Fiddle", "Shanai", "Tinkle Bell", "Agogo", "Steel Drums", "Woodblock",
            "Taiko Drum", "Melodic Tom", "Synth Drum", "Reverse Cymbal", "Guitar Fret Noise",
            "Breath Noise", "Seashore", "Bird Tweet", "Telephone Ring", "Helicopter",
            "Applause", "Gunshot"
        ]

        if 0 <= program < len(instrument_names):
            return instrument_names[program]
        return "Unknown"

# 全局MIDI处理器实例
midi_processor = MidiProcessor()