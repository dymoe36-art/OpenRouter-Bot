"""
Player module handling the main character's properties, movement, and progression.
"""

import pyxel
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum


class Direction(Enum):
    """Player facing direction."""
    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"


@dataclass
class PlayerStats:
    """Player statistics and attributes."""
    level: int = 1
    experience: int = 0
    experience_to_next: int = 100
    intelligence: int = 5
    creativity: int = 5
    focus: int = 5
    
    # Grades
    grades: Dict[str, List[int]] = field(default_factory=dict)
    
    def add_experience(self, amount: int) -> bool:
        """Add experience and check for level up."""
        self.experience += amount
        leveled_up = False
        
        while self.experience >= self.experience_to_next:
            self.experience -= self.experience_to_next
            self.level_up()
            leveled_up = True
            
        return leveled_up
        
    def level_up(self) -> None:
        """Level up the player."""
        self.level += 1
        self.experience_to_next = int(self.experience_to_next * 1.5)
        # Increase stats
        self.intelligence += 1
        self.creativity += 1
        self.focus += 1
        
    def add_grade(self, subject: str, grade: int) -> None:
        """Add a grade for a subject."""
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)
        
    def get_average_grade(self, subject: Optional[str] = None) -> float:
        """Get average grade, optionally for a specific subject."""
        if subject:
            grades = self.grades.get(subject, [])
            if not grades:
                return 0.0
            return sum(grades) / len(grades)
            
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
            
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert stats to dictionary for saving."""
        return {
            "level": self.level,
            "experience": self.experience,
            "experience_to_next": self.experience_to_next,
            "intelligence": self.intelligence,
            "creativity": self.creativity,
            "focus": self.focus,
            "grades": self.grades
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PlayerStats":
        """Load stats from dictionary."""
        stats = cls()
        for key, value in data.items():
            if hasattr(stats, key):
                setattr(stats, key, value)
        return stats


class Player:
    """Main player character class."""
    
    def __init__(self, game):
        """Initialize the player."""
        self.game = game
        self.settings = game.settings
        
        # Position (in pixels)
        self.x: float = 128.0
        self.y: float = 128.0
        
        # Movement
        self.speed: float = self.settings.PLAYER_SPEED
        self.direction: Direction = Direction.DOWN
        self.is_moving: bool = False
        self.move_timer: int = 0
        
        # Appearance
        self.sprite_name: str = "player_down"
        self.color: int = self.settings.PLAYER_COLOR
        
        # Stats and progression
        self.stats = PlayerStats()
        
        # Inventory
        self.inventory: List[str] = []
        
        # Quests
        self.active_quests: List[str] = []
        self.completed_quests: List[str] = []
        
        # Unlocked areas
        self.unlocked_areas: List[str] = ["entrance"]
        
        # Current location
        self.current_room: str = "entrance"
        
        # Animation
        self.anim_frame: int = 0
        self.anim_timer: int = 0
        
    def reset(self) -> None:
        """Reset player to initial state."""
        self.x = 128.0
        self.y = 128.0
        self.direction = Direction.DOWN
        self.stats = PlayerStats()
        self.inventory = []
        self.active_quests = []
        self.completed_quests = []
        self.unlocked_areas = ["entrance"]
        self.current_room = "entrance"
        
    def update(self) -> None:
        """Update player state every frame."""
        self._handle_input()
        self._update_animation()
        self._update_movement()
        
    def _handle_input(self) -> None:
        """Handle player input for movement."""
        dx = 0.0
        dy = 0.0
        self.is_moving = False
        
        if pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_W):
            dy = -self.speed
            self.direction = Direction.UP
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S):
            dy = self.speed
            self.direction = Direction.DOWN
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_A):
            dx = -self.speed
            self.direction = Direction.LEFT
            self.is_moving = True
        elif pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D):
            dx = self.speed
            self.direction = Direction.RIGHT
            self.is_moving = True
            
        # Update sprite based on direction
        self.sprite_name = f"player_{self.direction.value}"
        
        # Try to move
        if dx != 0 or dy != 0:
            new_x = self.x + dx
            new_y = self.y + dy
            
            # Check collision with walls
            if not self._check_collision(new_x, new_y):
                self.x = new_x
                self.y = new_y
                
    def _check_collision(self, x: float, y: float) -> bool:
        """Check if position collides with walls or obstacles."""
        # Get current map
        current_map = self.game.school.get_current_map()
        if not current_map:
            return False
            
        # Convert pixel position to tile coordinates
        tile_x = int(x // self.settings.TILE_SIZE)
        tile_y = int(y // self.settings.TILE_SIZE)
        
        # Check bounds
        if tile_x < 0 or tile_x >= current_map.width:
            return True
        if tile_y < 0 or tile_y >= current_map.height:
            return True
            
        # Check if tile is walkable
        tile = current_map.get_tile(tile_x, tile_y)
        return not tile.walkable
        
    def _update_movement(self) -> None:
        """Update movement-related timers and effects."""
        if self.is_moving:
            self.move_timer += 1
            # Play step sound periodically
            if self.move_timer % 15 == 0:
                self.game.audio_manager.play_sound("step")
        else:
            self.move_timer = 0
            
    def _update_animation(self) -> None:
        """Update player animation."""
        if self.is_moving:
            self.anim_timer += 1
            if self.anim_timer >= 8:
                self.anim_timer = 0
                self.anim_frame = (self.anim_frame + 1) % 4
        else:
            self.anim_frame = 0
            
    def draw(self) -> None:
        """Draw the player."""
        # Simple rectangle representation for now
        # In full version, would use sprites
        pyxel.rect(
            int(self.x),
            int(self.y),
            self.settings.PLAYER_WIDTH,
            self.settings.PLAYER_HEIGHT,
            self.color
        )
        
        # Draw direction indicator (eyes)
        eye_offset_x = 0
        eye_offset_y = 0
        
        if self.direction == Direction.UP:
            eye_offset_y = -1
        elif self.direction == Direction.DOWN:
            eye_offset_y = 1
        elif self.direction == Direction.LEFT:
            eye_offset_x = -1
        elif self.direction == Direction.RIGHT:
            eye_offset_x = 1
            
        pyxel.pset(
            int(self.x) + 2 + eye_offset_x,
            int(self.y) + 2 + eye_offset_y,
            0  # Black eyes
        )
        pyxel.pset(
            int(self.x) + 4 + eye_offset_x,
            int(self.y) + 2 + eye_offset_y,
            0  # Black eyes
        )
        
    def add_item(self, item_name: str) -> bool:
        """Add an item to inventory."""
        if item_name not in self.inventory:
            self.inventory.append(item_name)
            return True
        return False
        
    def remove_item(self, item_name: str) -> bool:
        """Remove an item from inventory."""
        if item_name in self.inventory:
            self.inventory.remove(item_name)
            return True
        return False
        
    def has_item(self, item_name: str) -> bool:
        """Check if player has an item."""
        return item_name in self.inventory
        
    def unlock_area(self, area_name: str) -> None:
        """Unlock a new area."""
        if area_name not in self.unlocked_areas:
            self.unlocked_areas.append(area_name)
            
    def is_area_unlocked(self, area_name: str) -> bool:
        """Check if an area is unlocked."""
        return area_name in self.unlocked_areas
        
    def start_quest(self, quest_id: str) -> None:
        """Start a new quest."""
        if quest_id not in self.active_quests and quest_id not in self.completed_quests:
            self.active_quests.append(quest_id)
            
    def complete_quest(self, quest_id: str) -> bool:
        """Complete a quest."""
        if quest_id in self.active_quests:
            self.active_quests.remove(quest_id)
            self.completed_quests.append(quest_id)
            return True
        return False
        
    def gain_experience(self, amount: int) -> bool:
        """Gain experience points."""
        leveled_up = self.stats.add_experience(amount)
        if leveled_up:
            self.game.audio_manager.play_sound("level_up")
        else:
            self.game.audio_manager.play_sound("exp_gain")
        return leveled_up
        
    def receive_grade(self, subject: str, grade: int) -> None:
        """Receive a grade for a subject."""
        self.stats.add_grade(subject, grade)
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert player state to dictionary for saving."""
        return {
            "x": self.x,
            "y": self.y,
            "direction": self.direction.value,
            "stats": self.stats.to_dict(),
            "inventory": self.inventory,
            "active_quests": self.active_quests,
            "completed_quests": self.completed_quests,
            "unlocked_areas": self.unlocked_areas,
            "current_room": self.current_room
        }
        
    def load_from_dict(self, data: Dict[str, Any]) -> None:
        """Load player state from dictionary."""
        self.x = data.get("x", 128.0)
        self.y = data.get("y", 128.0)
        self.direction = Direction(data.get("direction", "down"))
        self.stats = PlayerStats.from_dict(data.get("stats", {}))
        self.inventory = data.get("inventory", [])
        self.active_quests = data.get("active_quests", [])
        self.completed_quests = data.get("completed_quests", [])
        self.unlocked_areas = data.get("unlocked_areas", ["entrance"])
        self.current_room = data.get("current_room", "entrance")
