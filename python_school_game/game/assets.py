"""
Asset manager for loading and managing game resources.
Handles sprites, tiles, fonts, and other visual assets using Pyxel's built-in tools.
"""

import pyxel
from typing import Dict, Any, Optional
from pathlib import Path


class AssetManager:
    """Manages all game assets including sprites, tiles, and fonts."""
    
    def __init__(self):
        """Initialize the asset manager."""
        self.sprites: Dict[str, Any] = {}
        self.tiles: Dict[str, Any] = {}
        self.maps: Dict[str, Any] = {}
        self.fonts: Dict[str, Any] = {}
        self.assets_path = Path("data/assets")
        self.is_loaded = False
        
    def load_all(self) -> None:
        """Load all game assets."""
        self._load_color_palette()
        self._load_sprite_definitions()
        self._load_tile_definitions()
        self._load_map_definitions()
        self.is_loaded = True
        
    def _load_color_palette(self) -> None:
        """Define the game's color palette."""
        # Pyxel default palette is already good, but we can define semantic names
        self.colors = {
            "wall": 5,      # Dark gray
            "floor": 13,    # Light gray
            "door": 4,      # Brown
            "desk": 4,      # Brown
            "chair": 3,     # Dark green
            "blackboard": 0, # Black
            "computer": 12, # Cyan
            "book": 11,     # Light green
            "player": 8,    # Red
            "teacher": 4,   # Brown
            "student": 11,  # Light green
            "ui_bg": 1,     # Dark blue
            "ui_text": 14,  # White
            "ui_border": 6, # Light purple
            "success": 11,  # Light green
            "error": 8,     # Red
            "warning": 10,  # Yellow
            "info": 12      # Cyan
        }
        
    def _load_sprite_definitions(self) -> None:
        """Define sprite patterns for game objects."""
        # Player sprite (7x7) - Simple student character
        self.sprites["player_down"] = [
            "0001000",
            "0011100",
            "0111110",
            "1101011",
            "1111111",
            "0101010",
            "0101010"
        ]
        
        self.sprites["player_up"] = [
            "0001000",
            "0011100",
            "0111110",
            "1111111",
            "1101011",
            "0100010",
            "0100010"
        ]
        
        self.sprites["player_left"] = [
            "0001000",
            "0011100",
            "0111110",
            "1011111",
            "1111111",
            "0101010",
            "0101010"
        ]
        
        self.sprites["player_right"] = [
            "0001000",
            "0011100",
            "0111110",
            "1111101",
            "1111111",
            "0101010",
            "0101010"
        ]
        
        # Teacher sprite (7x7)
        self.sprites["teacher_down"] = [
            "0001000",
            "0011100",
            "0111110",
            "1111111",
            "1111111",
            "0111110",
            "0101010"
        ]
        
        # Student sprite (7x7)
        self.sprites["student_down"] = [
            "0001000",
            "0011100",
            "0111110",
            "1101011",
            "1111111",
            "0011100",
            "0010100"
        ]
        
        # Door sprite (8x8)
        self.sprites["door_closed"] = [
            "11111111",
            "10000001",
            "10000001",
            "10000001",
            "10000001",
            "10000001",
            "10000001",
            "11111111"
        ]
        
        self.sprites["door_open"] = [
            "11111111",
            "10000001",
            "10000001",
            "10000001",
            "10000001",
            "10000000",
            "10000000",
            "11111100"
        ]
        
        # Desk sprite (8x8)
        self.sprites["desk"] = [
            "11111111",
            "10000001",
            "10000001",
            "11111111",
            "10000001",
            "10000001",
            "10000001",
            "10000001"
        ]
        
        # Computer sprite (8x8)
        self.sprites["computer"] = [
            "00111100",
            "01111110",
            "01000010",
            "01000010",
            "01111110",
            "00111100",
            "00011000",
            "00111100"
        ]
        
        # Book sprite (8x8)
        self.sprites["book"] = [
            "00111100",
            "01111110",
            "01001110",
            "01001110",
            "01111110",
            "00111100",
            "00000000",
            "00000000"
        ]
        
        # Chair sprite (8x8)
        self.sprites["chair"] = [
            "00111100",
            "01100110",
            "01100110",
            "01111110",
            "00111100",
            "00100100",
            "00100100",
            "00100100"
        ]
        
        # Blackboard sprite (16x8)
        self.sprites["blackboard"] = [
            "1111111111111111",
            "1000000000000001",
            "1000000000000001",
            "1000000000000001",
            "1000000000000001",
            "1111111111111111",
            "0000000000000000",
            "0000000000000000"
        ]
        
        # Bell sprite (8x8)
        self.sprites["bell"] = [
            "00011000",
            "00111100",
            "01111110",
            "00111100",
            "00011000",
            "00011000",
            "00111100",
            "00000000"
        ]
        
    def _load_tile_definitions(self) -> None:
        """Define tile patterns for map construction."""
        # Floor tiles
        self.tiles["floor_1"] = [
            "........",
            "........",
            "........",
            "........",
            "........",
            "........",
            "........",
            "........"
        ]
        
        self.tiles["floor_2"] = [
            "........",
            "....#...",
            "........",
            "........",
            "........",
            "........",
            "...#....",
            "........"
        ]
        
        # Wall tiles
        self.tiles["wall"] = [
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555"
        ]
        
        self.tiles["wall_top"] = [
            "66666666",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555"
        ]
        
        # Window tile
        self.tiles["window"] = [
            "55666655",
            "55616655",
            "55666655",
            "55555555",
            "55555555",
            "55555555",
            "55555555",
            "55555555"
        ]
        
    def _load_map_definitions(self) -> None:
        """Define map layouts for different school areas."""
        # This will be expanded in the maps module
        self.maps["entrance"] = {
            "width": 32,
            "height": 24,
            "tiles": []
        }
        
    def get_sprite(self, name: str) -> Optional[list]:
        """Get a sprite by name."""
        return self.sprites.get(name)
        
    def get_tile(self, name: str) -> Optional[list]:
        """Get a tile by name."""
        return self.tiles.get(name)
        
    def get_color(self, name: str) -> int:
        """Get a color value by semantic name."""
        return self.colors.get(name, 0)
        
    def draw_sprite(self, name: str, x: int, y: int, 
                    color: Optional[int] = None, 
                    scale: int = 1) -> None:
        """Draw a sprite at the specified position."""
        sprite = self.sprites.get(name)
        if not sprite:
            return
            
        draw_color = color or self.colors.get("player", 8)
        
        for row_idx, row in enumerate(sprite):
            for col_idx, pixel in enumerate(row):
                if pixel != "0" and pixel != ".":
                    pyxel.pset(
                        x + col_idx * scale,
                        y + row_idx * scale,
                        draw_color
                    )
                    
    def draw_tiled_sprite(self, name: str, x: int, y: int,
                          color: Optional[int] = None,
                          scale: int = 1) -> None:
        """Draw a sprite that may be larger than standard size."""
        self.draw_sprite(name, x, y, color, scale)
