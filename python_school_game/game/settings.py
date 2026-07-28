"""
Game settings and configuration constants.
"""

from dataclasses import dataclass
from typing import Dict, Any


@dataclass
class Settings:
    """Game configuration settings."""
    
    # Screen settings
    SCREEN_WIDTH: int = 256
    SCREEN_HEIGHT: int = 256
    FPS: int = 30
    TILE_SIZE: int = 8
    
    # Colors (Pyxel color palette)
    COLOR_BLACK: int = 0
    COLOR_DARK_BLUE: int = 1
    COLOR_DARK_PURPLE: int = 2
    COLOR_DARK_GREEN: int = 3
    COLOR_BROWN: int = 4
    COLOR_DARK_GRAY: int = 5
    COLOR_LIGHT_PURPLE: int = 6
    COLOR_ORANGE: int = 7
    COLOR_RED: int = 8
    COLOR_PINK: int = 9
    COLOR_YELLOW: int = 10
    COLOR_LIGHT_GREEN: int = 11
    COLOR_CYAN: int = 12
    COLOR_LIGHT_GRAY: int = 13
    COLOR_WHITE: int = 14
    COLOR_PEACH: int = 15
    
    # Player settings
    PLAYER_SPEED: float = 1.0
    PLAYER_COLOR: int = 8  # Red
    PLAYER_WIDTH: int = 7
    PLAYER_HEIGHT: int = 7
    
    # NPC settings
    NPC_COLOR_TEACHER: int = 4  # Brown
    NPC_COLOR_STUDENT: int = 11  # Light green
    NPC_WIDTH: int = 7
    NPC_HEIGHT: int = 7
    
    # UI settings
    UI_FONT_SCALE: int = 1
    UI_PADDING: int = 4
    UI_BORDER_COLOR: int = 5
    UI_BG_COLOR: int = 1
    UI_TEXT_COLOR: int = 14
    
    # Lesson settings
    LESSON_BG_COLOR: int = 1
    LESSON_TEXT_COLOR: int = 14
    LESSON_SUCCESS_COLOR: int = 11
    LESSON_FAIL_COLOR: int = 8
    
    # Audio settings
    AUDIO_VOLUME_MUSIC: float = 0.7
    AUDIO_VOLUME_SFX: float = 0.8
    
    # Save settings
    MAX_SAVE_SLOTS: int = 3
    SAVE_DIR: str = "data/saves"
    
    def save_to_dict(self) -> Dict[str, Any]:
        """Convert settings to dictionary for saving."""
        return {
            "SCREEN_WIDTH": self.SCREEN_WIDTH,
            "SCREEN_HEIGHT": self.SCREEN_HEIGHT,
            "FPS": self.FPS,
            "TILE_SIZE": self.TILE_SIZE,
            "PLAYER_SPEED": self.PLAYER_SPEED,
            "AUDIO_VOLUME_MUSIC": self.AUDIO_VOLUME_MUSIC,
            "AUDIO_VOLUME_SFX": self.AUDIO_VOLUME_SFX
        }
        
    @classmethod
    def load_from_dict(cls, data: Dict[str, Any]) -> "Settings":
        """Load settings from dictionary."""
        settings = cls()
        for key, value in data.items():
            if hasattr(settings, key):
                setattr(settings, key, value)
        return settings
