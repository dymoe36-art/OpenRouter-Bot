"""
Game states enumeration and state manager.
"""

from enum import Enum, auto
from typing import Optional


class GameState(Enum):
    """Enumeration of all possible game states."""
    
    MAIN_MENU = auto()
    PLAYING = auto()
    DIALOGUE = auto()
    LESSON = auto()
    MINIGAME = auto()
    PAUSE_MENU = auto()
    SETTINGS = auto()
    LOAD_MENU = auto()
    SAVE_MENU = auto()
    MAP_SCREEN = auto()
    INVENTORY = auto()
    QUEST_LOG = auto()
    ACHIEVEMENTS = auto()
    LESSON_COMPLETE = auto()
    GAME_OVER = auto()
    CREDITS = auto()


class StateManager:
    """Manages game state transitions and history."""
    
    def __init__(self):
        """Initialize the state manager."""
        self.current_state: GameState = GameState.MAIN_MENU
        self.previous_state: Optional[GameState] = None
        self.state_history: list[GameState] = []
        self.max_history: int = 10
        
    def change_state(self, new_state: GameState) -> None:
        """Change to a new game state."""
        if self.current_state != new_state:
            self.previous_state = self.current_state
            self.state_history.append(self.current_state)
            
            # Limit history size
            if len(self.state_history) > self.max_history:
                self.state_history.pop(0)
                
            self.current_state = new_state
            
    def return_to_previous(self) -> None:
        """Return to the previous game state."""
        if self.previous_state is not None:
            self.current_state = self.previous_state
            self.previous_state = None
            
    def go_back(self) -> Optional[GameState]:
        """Go back to the last state in history."""
        if self.state_history:
            self.previous_state = self.current_state
            self.current_state = self.state_history.pop()
            return self.current_state
        return None
        
    def clear_history(self) -> None:
        """Clear the state history."""
        self.state_history.clear()
        self.previous_state = None
        
    def is_in_game(self) -> bool:
        """Check if the game is in a playing state."""
        return self.current_state == GameState.PLAYING
        
    def is_in_menu(self) -> bool:
        """Check if the game is in any menu state."""
        menu_states = [
            GameState.MAIN_MENU,
            GameState.PAUSE_MENU,
            GameState.SETTINGS,
            GameState.LOAD_MENU,
            GameState.SAVE_MENU
        ]
        return self.current_state in menu_states
        
    def is_in_lesson(self) -> bool:
        """Check if the game is in a lesson or minigame state."""
        lesson_states = [GameState.LESSON, GameState.MINIGAME, GameState.LESSON_COMPLETE]
        return self.current_state in lesson_states
