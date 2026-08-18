"""
UI Manager handling all user interface elements.
"""

import pyxel
from typing import Dict, Any, Optional, List


class UIManager:
    """Manages all UI elements including menus, HUD, and dialogues."""
    
    def __init__(self, game):
        """Initialize the UI manager."""
        self.game = game
        self.settings = game.settings
        
        # Menu state
        self.menu_selection = 0
        self.menu_items = []
        
        # Dialogue state
        self.dialogue_active = False
        self.dialogue_npc_id: Optional[str] = None
        self.dialogue_nodes: Dict[str, Any] = {}
        self.current_node_id: str = "greeting"
        self.text_index = 0
        self.text_speed = 2  # characters per frame
        self.displayed_text = ""
        self.full_text = ""
        self.choices: List[str] = []
        self.choice_selection = 0
        
        # HUD elements
        self.show_map = False
        self.show_inventory = False
        self.show_quests = False
        
        # Notifications
        self.notifications: List[Dict[str, Any]] = []
        
    def update(self) -> None:
        """Update UI state."""
        self._update_notifications()
        
    def _update_notifications(self) -> None:
        """Update notification timers."""
        self.notifications = [n for n in self.notifications if n.get("timer", 0) > 0]
        for notif in self.notifications:
            notif["timer"] -= 1
            
    def update_main_menu(self) -> None:
        """Update main menu input."""
        if pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_S):
            self.menu_selection = (self.menu_selection + 1) % len(self.menu_items)
            self.game.audio_manager.play_sound("menu_select")
        elif pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.KEY_W):
            self.menu_selection = (self.menu_selection - 1) % len(self.menu_items)
            self.game.audio_manager.play_sound("menu_select")
        elif pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_Z) or pyxel.btnp(pyxel.KEY_ENTER):
            self._handle_menu_select()
            
    def _handle_menu_select(self) -> None:
        """Handle menu selection."""
        self.game.audio_manager.play_sound("menu_select")
        if self.menu_selection == 0:
            self.game.start_new_game()
        elif self.menu_selection == 1:
            self.game.current_state = self.game.state_manager.change_state(
                type(self.game.state_manager).LOAD_MENU
            )
        elif self.menu_selection == 2:
            self.game.current_state = self.game.state_manager.change_state(
                type(self.game.state_manager).SETTINGS
            )
        elif self.menu_selection == 3:
            pyxel.quit()
            
    def update_pause_menu(self) -> None:
        """Update pause menu input."""
        if pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_S):
            self.menu_selection = (self.menu_selection + 1) % len(self.menu_items)
            self.game.audio_manager.play_sound("menu_select")
        elif pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.KEY_W):
            self.menu_selection = (self.menu_selection - 1) % len(self.menu_items)
            self.game.audio_manager.play_sound("menu_select")
        elif pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_Z) or pyxel.btnp(pyxel.KEY_ENTER):
            self._handle_pause_menu_select()
        elif pyxel.btnp(pyxel.KEY_ESCAPE):
            self.game.current_state = self.game.states.PLAYING
            
    def _handle_pause_menu_select(self) -> None:
        """Handle pause menu selection."""
        if self.menu_selection == 0:
            self.game.current_state = self.game.states.PLAYING
        elif self.menu_selection == 1:
            self.game.save_game()
            self.game.current_state = self.game.states.PLAYING
        elif self.menu_selection == 2:
            self.game.current_state = self.game.states.MAIN_MENU
            
    def update_dialogue(self) -> None:
        """Update dialogue state."""
        # Type out text
        if self.text_index < len(self.full_text):
            self.text_index += self.text_speed
            self.displayed_text = self.full_text[:self.text_index]
            if self.text_index >= len(self.full_text):
                self.displayed_text = self.full_text
                
        # Handle input
        if pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_Z):
            if self.text_index < len(self.full_text):
                # Show full text immediately
                self.text_index = len(self.full_text)
                self.displayed_text = self.full_text
            else:
                # Move to next choice or node
                if self.choices:
                    pass  # Wait for choice selection
                else:
                    self.game.end_dialogue()
                    
        # Choice navigation
        if self.choices:
            if pyxel.btnp(pyxel.KEY_DOWN) or pyxel.btnp(pyxel.KEY_S):
                self.choice_selection = (self.choice_selection + 1) % len(self.choices)
                self.game.audio_manager.play_sound("menu_select")
            elif pyxel.btnp(pyxel.KEY_UP) or pyxel.btnp(pyxel.KEY_W):
                self.choice_selection = (self.choice_selection - 1) % len(self.choices)
                self.game.audio_manager.play_sound("menu_select")
            elif pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_Z):
                self._handle_dialogue_choice()
                
    def _handle_dialogue_choice(self) -> None:
        """Handle dialogue choice selection."""
        if self.choices and self.choice_selection < len(self.choices):
            choice = self.choices[self.choice_selection]
            current_node = self.dialogue_nodes.get(self.current_node_id, {})
            next_nodes = current_node.get("next_nodes", {})
            
            if choice in next_nodes or choice == "back":
                # Load next node
                self.current_node_id = choice
                next_node_data = self.dialogue_nodes.get(choice, {})
                self.full_text = next_node_data.get("text", "")
                self.displayed_text = ""
                self.text_index = 0
                self.choices = next_node_data.get("choices", [])
                self.choice_selection = 0
                self.game.audio_manager.play_sound("dialogue_next")
                
                # Check for action
                action = next_node_data.get("action")
                if action == "start_lesson":
                    self.game.end_dialogue()
                    # Open lesson menu
            elif choice == "goodbye":
                self.game.end_dialogue()
                
    def update_hud(self) -> None:
        """Update HUD state."""
        if pyxel.btnp(pyxel.KEY_M):
            self.show_map = not self.show_map
        if pyxel.btnp(pyxel.KEY_I):
            self.show_inventory = not self.show_inventory
        if pyxel.btnp(pyxel.KEY_Q):
            self.show_quests = not self.show_quests
            
    def draw_main_menu(self) -> None:
        """Draw the main menu."""
        # Background
        pyxel.cls(1)
        
        # Title
        title = "PYTHON SCHOOL RPG"
        pyxel.text(
            (256 - len(title) * 8) // 2,
            40,
            title,
            11
        )
        
        # Subtitle
        subtitle = "Изучай Python в школе!"
        pyxel.text(
            (256 - len(subtitle) * 6) // 2,
            56,
            subtitle,
            14
        )
        
        # Menu items
        self.menu_items = ["Новая игра", "Загрузить", "Настройки", "Выход"]
        
        for i, item in enumerate(self.menu_items):
            color = 10 if i == self.menu_selection else 14
            x = (256 - len(item) * 8) // 2
            y = 100 + i * 20
            
            # Selection indicator
            if i == self.menu_selection:
                pyxel.text(x - 10, y, ">", 10)
                
            pyxel.text(x, y, item, color)
            
        # Version
        pyxel.text(4, 240, "v1.0.0", 5)
        
    def draw_pause_menu(self) -> None:
        """Draw the pause menu overlay."""
        # Semi-transparent overlay
        pyxel.rect(0, 0, 256, 256, 0)
        pyxel.pal(0, 1)  # Make black semi-visible
        
        # Menu box
        pyxel.rectb(40, 60, 176, 120, 14)
        pyxel.rect(42, 62, 172, 116, 1)
        
        # Title
        pyxel.text(96, 70, "ПАУЗА", 14)
        
        # Menu items
        self.menu_items = ["Продолжить", "Сохранить", "В меню"]
        
        for i, item in enumerate(self.menu_items):
            color = 10 if i == self.menu_selection else 14
            x = 60
            y = 90 + i * 20
            
            if i == self.menu_selection:
                pyxel.text(x - 10, y, ">", 10)
                
            pyxel.text(x, y, item, color)
            
        pyxel.pal(0, 0)  # Reset palette
        
    def draw_dialogue(self) -> None:
        """Draw dialogue box."""
        # Dialogue box background
        pyxel.rect(8, 180, 240, 68, 1)
        pyxel.rectb(8, 180, 240, 68, 14)
        
        # Speaker name
        npc = self.game.school.npcs.get(self.dialogue_npc_id)
        speaker_name = npc.name if npc else "???"
        pyxel.rect(16, 174, 60, 10, 4)
        pyxel.text(20, 176, speaker_name, 14)
        
        # Dialogue text
        pyxel.text(16, 188, self.displayed_text, 14)
        
        # Choices
        if self.choices and self.text_index >= len(self.full_text):
            for i, choice in enumerate(self.choices):
                color = 10 if i == self.choice_selection else 14
                y = 210 + i * 12
                
                if i == self.choice_selection:
                    pyxel.text(20, y, "> ", 10)
                    pyxel.text(32, y, choice, color)
                else:
                    pyxel.text(32, y, choice, color)
                    
        # Continue indicator
        if self.text_index >= len(self.full_text) and not self.choices:
            if pyxel.frame_count % 30 < 15:
                pyxel.text(230, 240, "▼", 14)
                
    def draw_hud(self) -> None:
        """Draw the heads-up display."""
        player = self.game.player
        stats = player.stats
        
        # Level and XP bar
        pyxel.rect(0, 10, 60, 6, 0)
        pyxel.rectb(0, 10, 60, 6, 14)
        xp_percent = stats.experience / stats.experience_to_next
        pyxel.rect(1, 11, int(58 * xp_percent), 4, 10)
        pyxel.text(2, 12, f"Lv.{stats.level}", 14)
        
        # Location
        room = self.game.school.map_manager.get_current_room()
        if room:
            pyxel.rect(180, 10, 74, 6, 0)
            pyxel.rectb(180, 10, 74, 6, 14)
            pyxel.text(184, 12, room.name[:10], 14)
            
        # Notifications
        for i, notif in enumerate(self.notifications):
            y = 220 - i * 12
            color = notif.get("color", 14)
            pyxel.text(8, y, notif.get("text", ""), color)
            
        # Map overlay
        if self.show_map:
            self._draw_minimap()
            
        # Inventory overlay
        if self.show_inventory:
            self._draw_inventory()
            
        # Quest log overlay
        if self.show_quests:
            self._draw_quests()
            
    def _draw_minimap(self) -> None:
        """Draw minimap overlay."""
        pyxel.rect(160, 40, 90, 70, 0)
        pyxel.rectb(160, 40, 90, 70, 14)
        pyxel.text(164, 44, "КАРТА", 14)
        # Simplified map representation would go here
        
    def _draw_inventory(self) -> None:
        """Draw inventory overlay."""
        pyxel.rect(40, 60, 176, 120, 0)
        pyxel.rectb(40, 60, 176, 120, 14)
        pyxel.text(44, 64, "ИНВЕНТАРЬ", 14)
        
        player = self.game.player
        for i, item in enumerate(player.inventory[:8]):
            pyxel.text(48, 76 + i * 10, f"- {item}", 14)
            
        if not player.inventory:
            pyxel.text(48, 88, "Пусто", 5)
            
    def _draw_quests(self) -> None:
        """Draw quest log overlay."""
        pyxel.rect(40, 60, 176, 120, 0)
        pyxel.rectb(40, 60, 176, 120, 14)
        pyxel.text(44, 64, "ЗАДАНИЯ", 14)
        
        player = self.game.player
        for i, quest in enumerate(player.active_quests[:5]):
            pyxel.text(48, 76 + i * 10, f"- {quest}", 14)
            
        if not player.active_quests:
            pyxel.text(48, 88, "Нет активных заданий", 5)
            
    def start_dialogue(self, npc_id: str, dialogue_data: dict) -> None:
        """Start a dialogue with an NPC."""
        self.dialogue_active = True
        self.dialogue_npc_id = npc_id
        self.dialogue_nodes = dialogue_data.get("nodes", {})
        self.current_node_id = dialogue_data.get("current", "greeting")
        
        # Load initial node
        node_data = self.dialogue_nodes.get(self.current_node_id, {})
        self.full_text = node_data.get("text", "")
        self.displayed_text = ""
        self.text_index = 0
        self.choices = node_data.get("choices", [])
        self.choice_selection = 0
        
        self.game.audio_manager.play_sound("dialogue_next")
        
    def end_dialogue(self) -> None:
        """End the current dialogue."""
        self.dialogue_active = False
        self.dialogue_npc_id = None
        self.dialogue_nodes = {}
        
    def show_notification(self, text: str, color: int = 14, duration: int = 120) -> None:
        """Show a temporary notification."""
        self.notifications.append({
            "text": text,
            "color": color,
            "timer": duration
        })
