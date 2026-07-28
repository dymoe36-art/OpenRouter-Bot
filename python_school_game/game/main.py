"""
Python School RPG - Main Entry Point
A 2D educational RPG game built with Pyxel to teach Python programming.
"""

import pyxel
from game.settings import Settings
from game.assets import AssetManager
from game.audio import AudioManager
from game.ui import UIManager
from game.school import SchoolManager
from game.player import Player
from game.lessons import LessonManager
from game.save import SaveManager
from game.states import GameState, StateManager


class PythonSchoolGame:
    """Main game class managing all systems and game loop."""
    
    def __init__(self):
        """Initialize the game with all managers and systems."""
        self.settings = Settings()
        
        # Initialize Pyxel
        pyxel.init(
            width=self.settings.SCREEN_WIDTH,
            height=self.settings.SCREEN_HEIGHT,
            title="Python School RPG",
            fps=self.settings.FPS
        )
        
        # Initialize managers
        self.asset_manager = AssetManager()
        self.audio_manager = AudioManager()
        self.state_manager = StateManager()
        self.ui_manager = UIManager(self)
        self.save_manager = SaveManager()
        
        # Initialize game world
        self.school = SchoolManager(self)
        self.player = Player(self)
        self.lesson_manager = LessonManager(self)
        
        # Game state
        self.current_state = GameState.MAIN_MENU
        self.transition_alpha = 0
        self.is_transitioning = False
        
        # Load assets
        self._load_assets()
        
    def _load_assets(self) -> None:
        """Load all game assets."""
        self.asset_manager.load_all()
        self.audio_manager.load_all()
        
    def run(self) -> None:
        """Start the game loop."""
        pyxel.run(self.update, self.draw)
        
    def update(self) -> None:
        """Update game logic every frame."""
        # Handle global input
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            if self.current_state == GameState.PLAYING:
                self.current_state = GameState.PAUSE_MENU
            elif self.current_state == GameState.PAUSE_MENU:
                self.current_state = GameState.PLAYING
                
        # Update based on current state
        if self.is_transitioning:
            self._update_transition()
        else:
            self._update_current_state()
            
        # Update managers
        self.audio_manager.update()
        self.ui_manager.update()
        
    def _update_transition(self) -> None:
        """Handle screen transition effects."""
        if self.transition_alpha < 16:
            self.transition_alpha += 1
        else:
            self.is_transitioning = False
            self.transition_alpha = 0
            
    def _update_current_state(self) -> None:
        """Update logic based on current game state."""
        if self.current_state == GameState.MAIN_MENU:
            self.ui_manager.update_main_menu()
        elif self.current_state == GameState.PLAYING:
            self._update_playing()
        elif self.current_state == GameState.DIALOGUE:
            self.ui_manager.update_dialogue()
        elif self.current_state == GameState.LESSON:
            self.lesson_manager.update()
        elif self.current_state == GameState.MINIGAME:
            self.lesson_manager.update_minigame()
        elif self.current_state == GameState.PAUSE_MENU:
            self.ui_manager.update_pause_menu()
            
    def _update_playing(self) -> None:
        """Update playing state logic."""
        self.player.update()
        self.school.update()
        self.ui_manager.update_hud()
        
        # Check for collisions with NPCs
        self.school.check_npc_collisions(self.player)
        
        # Check for door interactions
        self.school.check_door_interactions(self.player)
        
    def draw(self) -> None:
        """Draw everything every frame."""
        pyxel.cls(13)  # Light background color
        
        if self.current_state == GameState.MAIN_MENU:
            self.ui_manager.draw_main_menu()
        elif self.current_state == GameState.PLAYING:
            self._draw_playing()
        elif self.current_state == GameState.DIALOGUE:
            self._draw_playing()
            self.ui_manager.draw_dialogue()
        elif self.current_state == GameState.LESSON:
            self.lesson_manager.draw()
        elif self.current_state == GameState.MINIGAME:
            self.lesson_manager.draw_minigame()
        elif self.current_state == GameState.PAUSE_MENU:
            self._draw_playing()
            self.ui_manager.draw_pause_menu()
            
        # Draw transition effect
        if self.is_transitioning:
            self._draw_transition()
            
        # Draw UI overlay
        if self.current_state in [GameState.PLAYING, GameState.DIALOGUE]:
            self.ui_manager.draw_hud()
            
    def _draw_playing(self) -> None:
        """Draw the playing state."""
        self.school.draw()
        self.player.draw()
        
    def _draw_transition(self) -> None:
        """Draw screen transition effect."""
        pyxel.rect(0, 0, self.settings.SCREEN_WIDTH, self.settings.SCREEN_HEIGHT, 0)
        pyxel.pal(0, 0)  # Ensure black is black
        
    def start_new_game(self) -> None:
        """Start a new game session."""
        self.player.reset()
        self.school.reset()
        self.lesson_manager.reset()
        self.current_state = GameState.PLAYING
        self.audio_manager.play_music("school_theme")
        
    def load_game(self, save_slot: int = 0) -> bool:
        """Load game from save file."""
        save_data = self.save_manager.load(save_slot)
        if save_data:
            self.player.load_from_dict(save_data["player"])
            self.school.load_from_dict(save_data["school"])
            self.lesson_manager.load_from_dict(save_data["lessons"])
            self.current_state = GameState.PLAYING
            self.audio_manager.play_music("school_theme")
            return True
        return False
        
    def save_game(self, save_slot: int = 0) -> bool:
        """Save current game state."""
        save_data = {
            "player": self.player.save_to_dict(),
            "school": self.school.save_to_dict(),
            "lessons": self.lesson_manager.save_to_dict(),
            "settings": self.settings.save_to_dict()
        }
        return self.save_manager.save(save_data, save_slot)
        
    def start_lesson(self, lesson_id: str) -> None:
        """Start a specific lesson."""
        self.lesson_manager.start_lesson(lesson_id)
        self.current_state = GameState.LESSON
        
    def start_minigame(self, minigame_type: str, lesson_data: dict) -> None:
        """Start a minigame for a lesson."""
        self.lesson_manager.start_minigame(minigame_type, lesson_data)
        self.current_state = GameState.MINIGAME
        
    def return_to_school(self) -> None:
        """Return from lesson/minigame to school."""
        self.current_state = GameState.PLAYING
        
    def show_dialogue(self, npc_id: str, dialogue_tree: dict) -> None:
        """Show dialogue with an NPC."""
        self.ui_manager.start_dialogue(npc_id, dialogue_tree)
        self.current_state = GameState.DIALOGUE
        
    def end_dialogue(self) -> None:
        """End current dialogue."""
        self.ui_manager.end_dialogue()
        if self.current_state == GameState.DIALOGUE:
            self.current_state = GameState.PLAYING


def main():
    """Entry point for the game."""
    game = PythonSchoolGame()
    game.run()


if __name__ == "__main__":
    main()
