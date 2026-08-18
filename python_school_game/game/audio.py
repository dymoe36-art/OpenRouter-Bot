"""
Audio manager for handling music and sound effects using Pyxel's built-in audio system.
"""

import pyxel
from typing import Dict, Optional
from dataclasses import dataclass


@dataclass
class SoundEffect:
    """Represents a sound effect with its properties."""
    name: str
    note: str
    duration: int
    volume: int = 7
    effect_type: str = "sfx"


@dataclass
class MusicTrack:
    """Represents a music track with its properties."""
    name: str
    pattern: list
    tempo: int = 120
    volume: int = 5


class AudioManager:
    """Manages all audio including music and sound effects."""
    
    def __init__(self):
        """Initialize the audio manager."""
        self.sounds: Dict[str, SoundEffect] = {}
        self.music: Dict[str, MusicTrack] = {}
        self.current_music: Optional[str] = None
        self.music_playing = False
        self.sound_enabled = True
        self.music_enabled = True
        self.music_volume = 0.7
        self.sfx_volume = 0.8
        
        # Define all sounds and music
        self._define_sounds()
        self._define_music()
        
    def _define_sounds(self) -> None:
        """Define all sound effects for the game."""
        
        # Step sound
        self.sounds["step"] = SoundEffect(
            name="step",
            note="C-2",
            duration=4,
            volume=3
        )
        
        # Door open sound
        self.sounds["door_open"] = SoundEffect(
            name="door_open",
            note="G-3",
            duration=8,
            volume=5
        )
        
        # Door close sound
        self.sounds["door_close"] = SoundEffect(
            name="door_close",
            note="E-3",
            duration=6,
            volume=4
        )
        
        # Bell sound (school bell)
        self.sounds["bell"] = SoundEffect(
            name="bell",
            note="C-5E-5G-5C-6",
            duration=30,
            volume=7
        )
        
        # Experience gain sound
        self.sounds["exp_gain"] = SoundEffect(
            name="exp_gain",
            note="C-4E-4G-4C-5",
            duration=15,
            volume=6
        )
        
        # Level up sound
        self.sounds["level_up"] = SoundEffect(
            name="level_up",
            note="C-4E-4G-4C-5E-5G-5C-6",
            duration=25,
            volume=7
        )
        
        # Success sound
        self.sounds["success"] = SoundEffect(
            name="success",
            note="C-5E-5G-5",
            duration=12,
            volume=6
        )
        
        # Error sound
        self.sounds["error"] = SoundEffect(
            name="error",
            note="C-3D#3",
            duration=10,
            volume=5
        )
        
        # Dialogue next sound
        self.sounds["dialogue_next"] = SoundEffect(
            name="dialogue_next",
            note="C-4",
            duration=2,
            volume=3
        )
        
        # Menu select sound
        self.sounds["menu_select"] = SoundEffect(
            name="menu_select",
            note="E-4",
            duration=4,
            volume=4
        )
        
        # Menu cancel sound
        self.sounds["menu_cancel"] = SoundEffect(
            name="menu_cancel",
            note="C-3",
            duration=4,
            volume=4
        )
        
        # Lesson start sound
        self.sounds["lesson_start"] = SoundEffect(
            name="lesson_start",
            note="G-4C-5",
            duration=10,
            volume=5
        )
        
        # Lesson complete sound
        self.sounds["lesson_complete"] = SoundEffect(
            name="lesson_complete",
            note="C-5E-5G-5C-6E-6",
            duration=20,
            volume=7
        )
        
        # Book open sound
        self.sounds["book_open"] = SoundEffect(
            name="book_open",
            note="E-3",
            duration=6,
            volume=3
        )
        
        # Computer type sound
        self.sounds["computer_type"] = SoundEffect(
            name="computer_type",
            note="C-6",
            duration=2,
            volume=2
        )
        
        # Save game sound
        self.sounds["save"] = SoundEffect(
            name="save",
            note="C-4E-4G-4",
            duration=12,
            volume=5
        )
        
        # Load game sound
        self.sounds["load"] = SoundEffect(
            name="load",
            note="G-4E-4C-4",
            duration=12,
            volume=5
        )
        
    def _define_music(self) -> None:
        """Define all music tracks for the game."""
        
        # Main menu theme - calm and inviting
        self.music["main_menu"] = MusicTrack(
            name="main_menu",
            pattern=[
                "C-4..E-4..G-4..C-5..",
                "E-4..G-4..C-5..E-5..",
                "G-4..C-5..E-5..G-5..",
                "C-5..E-5..G-5..C-6.."
            ],
            tempo=100,
            volume=5
        )
        
        # School theme - upbeat and energetic
        self.music["school_theme"] = MusicTrack(
            name="school_theme",
            pattern=[
                "C-4.E-4.G-4.C-5.E-4.G-4.",
                "F-4.A-4.C-5.F-5.A-4.C-5.",
                "G-4.B-4.D-5.G-5.B-4.D-5.",
                "C-5.E-5.G-5.C-6.E-5.G-5."
            ],
            tempo=120,
            volume=5
        )
        
        # Lesson theme - focused and calm
        self.music["lesson_theme"] = MusicTrack(
            name="lesson_theme",
            pattern=[
                "C-4....E-4....G-4....",
                "A-4....C-5....E-5....",
                "F-4....A-4....C-5....",
                "G-4....B-4....D-5...."
            ],
            tempo=90,
            volume=4
        )
        
        # Minigame theme - fast and exciting
        self.music["minigame_theme"] = MusicTrack(
            name="minigame_theme",
            pattern=[
                "C-5.E-5.G-5.C-6.G-5.E-5.",
                "F-5.A-5.C-6.F-6.C-6.A-5.",
                "G-5.B-5.D-6.G-6.D-6.B-5.",
                "C-6.E-6.G-6.C-7.G-6.E-6."
            ],
            tempo=140,
            volume=6
        )
        
        # Victory theme - triumphant
        self.music["victory"] = MusicTrack(
            name="victory",
            pattern=[
                "C-4..E-4..G-4..C-5..E-5..G-5..",
                "F-4..A-4..C-5..F-5..A-5..C-6..",
                "G-4..B-4..D-5..G-5..B-5..D-6..",
                "C-5..E-5..G-5..C-6..E-6..G-6.."
            ],
            tempo=130,
            volume=6
        )
        
        # Evening/slow theme
        self.music["evening"] = MusicTrack(
            name="evening",
            pattern=[
                "C-4......E-4......G-4......",
                "E-4......G-4......C-5......",
                "F-4......A-4......C-5......",
                "G-4......B-4......D-5......"
            ],
            tempo=70,
            volume=4
        )
        
    def load_all(self) -> None:
        """Load all audio assets (initialize Pyxel sound system)."""
        # Pyxel's sound system is procedural, so we just ensure definitions are ready
        pass
        
    def play_sound(self, sound_name: str) -> None:
        """Play a sound effect."""
        if not self.sound_enabled:
            return
            
        sound = self.sounds.get(sound_name)
        if not sound:
            return
            
        # Parse notes and play
        try:
            # Simple implementation using Pyxel's beep
            note_map = {
                "C": 0, "D": 2, "E": 4, "F": 5,
                "G": 7, "A": 9, "B": 11
            }
            
            # Extract base note and octave
            base_note = sound.note.split("-")[0] if "-" in sound.note else sound.note[0]
            octave = int(sound.note.split("-")[1]) if "-" in sound.note else 4
            
            if base_note in note_map:
                tone = note_map[base_note] + (octave * 12)
                pyxel.play(0, tone, duration=sound.duration, volume=int(sound.volume * self.sfx_volume))
        except Exception:
            pass  # Silent fail for audio
            
    def play_music(self, track_name: str) -> None:
        """Play a music track."""
        if not self.music_enabled:
            return
            
        track = self.music.get(track_name)
        if not track:
            return
            
        self.current_music = track_name
        self.music_playing = True
        
        # For now, we'll use a simple approach
        # In a full implementation, this would use Pyxel's music channels
        try:
            # Play the first pattern as a loop
            if track.pattern:
                # Simplified music playback
                pass
        except Exception:
            pass
            
    def stop_music(self) -> None:
        """Stop currently playing music."""
        self.music_playing = False
        self.current_music = None
        pyxel.stop()
        
    def pause_music(self) -> None:
        """Pause currently playing music."""
        self.music_playing = False
        
    def resume_music(self) -> None:
        """Resume paused music."""
        if self.current_music:
            self.music_playing = True
            self.play_music(self.current_music)
            
    def update(self) -> None:
        """Update audio system (handle looping, etc.)."""
        # In a full implementation, this would handle music sequencing
        pass
        
    def set_music_volume(self, volume: float) -> None:
        """Set music volume (0.0 to 1.0)."""
        self.music_volume = max(0.0, min(1.0, volume))
        
    def set_sfx_volume(self, volume: float) -> None:
        """Set sound effects volume (0.0 to 1.0)."""
        self.sfx_volume = max(0.0, min(1.0, volume))
        
    def toggle_sound(self) -> None:
        """Toggle sound effects on/off."""
        self.sound_enabled = not self.sound_enabled
        
    def toggle_music(self) -> None:
        """Toggle music on/off."""
        self.music_enabled = not self.music_enabled
        if not self.music_enabled:
            self.stop_music()
