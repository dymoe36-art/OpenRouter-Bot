"""
School manager handling the game world, NPCs, and room transitions.
"""

import pyxel
from typing import Dict, Any, List, Optional
from game.maps import MapManager, Room
from game.npc import NPC, NPCType, DialogueNode
from game.player import Player


class SchoolManager:
    """Manages the school environment including rooms, NPCs, and interactions."""
    
    def __init__(self, game):
        """Initialize the school manager."""
        self.game = game
        self.map_manager = MapManager()
        self.npcs: Dict[str, NPC] = {}
        self.interaction_range = 16.0  # pixels
        self._create_npcs()
        
    def _create_npcs(self) -> None:
        """Create all NPCs in the school."""
        # Teachers
        self._add_npc(
            npc_id="teacher_informatics",
            npc_type=NPCType.TEACHER,
            name="Мария Ивановна",
            x=96, y=32,
            room="classroom_informatics"
        )
        
        self._add_npc(
            npc_id="teacher_math",
            npc_type=NPCType.TEACHER,
            name="Пётр Сергеевич",
            x=96, y=32,
            room="classroom_math"
        )
        
        self._add_npc(
            npc_id="teacher_russian",
            npc_type=NPCType.TEACHER,
            name="Елена Владимировна",
            x=96, y=32,
            room="classroom_russian"
        )
        
        # Students
        self._add_npc(
            npc_id="student_1",
            npc_type=NPCType.STUDENT,
            name="Алексей",
            x=64, y=80,
            room="hallway_1f"
        )
        
        self._add_npc(
            npc_id="student_2",
            npc_type=NPCType.STUDENT,
            name="Дмитрий",
            x=120, y=80,
            room="hallway_1f"
        )
        
        self._add_npc(
            npc_id="student_3",
            npc_type=NPCType.STUDENT,
            name="Ольга",
            x=150, y=100,
            room="library"
        )
        
        # Staff
        self._add_npc(
            npc_id="guard",
            npc_type=NPCType.STAFF,
            name="Николай Петрович",
            x=40, y=100,
            room="entrance"
        )
        
        # Director
        self._add_npc(
            npc_id="director",
            npc_type=NPCType.DIRECTOR,
            name="Виктор Антонович",
            x=80, y=48,
            room="director_office"
        )
        
    def _add_npc(self, npc_id: str, npc_type: NPCType, name: str,
                 x: float, y: float, room: str) -> None:
        """Add an NPC to the school."""
        npc = NPC(npc_id, npc_type, name, x, y, room)
        self.npcs[npc_id] = npc
        
        # Add NPC to room's NPC list
        room_obj = self.map_manager.get_room(room)
        if room_obj and npc_id not in room_obj.npcs:
            room_obj.npcs.append(npc_id)
            
    def update(self) -> None:
        """Update school state."""
        current_room = self.map_manager.current_room
        if not current_room:
            return
            
        # Update NPCs in current room
        for npc in self.npcs.values():
            if npc.room == current_room:
                npc.update()
                
    def draw(self) -> None:
        """Draw the current room and NPCs."""
        current_room = self.map_manager.get_current_room()
        if not current_room:
            return
            
        # Draw room tiles
        self._draw_room(current_room)
        
        # Draw NPCs in current room
        for npc in self.npcs.values():
            if npc.room == current_room:
                npc.draw()
                
        # Draw room name
        self._draw_room_info(current_room)
        
    def _draw_room(self, room: Room) -> None:
        """Draw room tiles."""
        tile_size = self.game.settings.TILE_SIZE
        
        # Calculate visible area (simple camera)
        start_x = max(0, int(self.game.player.x // tile_size) - 16)
        start_y = max(0, int(self.game.player.y // tile_size) - 12)
        end_x = min(room.width, start_x + 32)
        end_y = min(room.height, start_y + 24)
        
        for x in range(start_x, end_x):
            for y in range(start_y, end_y):
                tile = room.get_tile(x, y)
                if tile:
                    screen_x = x * tile_size
                    screen_y = y * tile_size
                    self._draw_tile(tile, screen_x, screen_y)
                    
    def _draw_tile(self, tile, x: int, y: int) -> None:
        """Draw a single tile."""
        colors = {
            "floor": 13,
            "floor_gym": 11,
            "wall": 5,
            "door": 4,
            "door_exit": 3,
            "window": 12,
            "desk": 4,
            "chair": 3,
            "blackboard": 0,
            "computer": 12,
            "bookshelf": 4,
            "table": 4,
            "counter": 6,
            "stairs": 7,
            "railing": 5,
            "court_line": 14
        }
        
        color = colors.get(tile.tile_type, 13)
        pyxel.rect(x, y, 8, 8, color)
        
        # Add details for certain tiles
        if tile.tile_type == "computer":
            pyxel.rect(x + 2, y + 2, 4, 3, 14)
        elif tile.tile_type == "blackboard":
            pyxel.rect(x + 1, y + 2, 6, 4, 11)
        elif tile.tile_type == "door":
            pyxel.rect(x + 2, y + 1, 4, 6, 2)
        elif tile.tile_type == "window":
            pyxel.rect(x + 2, y + 2, 4, 4, 12)
            
    def _draw_room_info(self, room: Room) -> None:
        """Draw room name and description."""
        # Room name at top
        pyxel.rect(0, 0, 256, 10, 1)
        pyxel.text(4, 2, room.name, 14)
        
    def get_current_map(self) -> Optional[Room]:
        """Get the current room/map."""
        return self.map_manager.get_current_room()
        
    def check_npc_collisions(self, player: Player) -> None:
        """Check for collisions/interactions with NPCs."""
        current_room = self.map_manager.current_room
        if not current_room:
            return
            
        for npc in self.npcs.values():
            if npc.room != current_room:
                continue
                
            # Calculate distance
            dx = player.x - npc.x
            dy = player.y - npc.y
            distance = (dx * dx + dy * dy) ** 0.5
            
            if distance < self.interaction_range:
                # Show interaction prompt
                self._draw_interaction_prompt(npc)
                
                # Check for interaction input
                if pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_Z):
                    self._start_conversation(npc)
                    
    def _draw_interaction_prompt(self, npc: NPC) -> None:
        """Draw interaction prompt above NPC."""
        pyxel.rect(int(npc.x) - 8, int(npc.y) - 12, 24, 8, 0)
        pyxel.text(int(npc.x) - 4, int(npc.y) - 10, "!", 14)
        
    def _start_conversation(self, npc: NPC) -> None:
        """Start conversation with an NPC."""
        dialogue_node = npc.start_conversation()
        if dialogue_node:
            self.game.show_dialogue(npc.npc_id, {
                "current": "greeting",
                "nodes": {k: v.to_dict() for k, v in npc.dialogue_tree.items()}
            })
            
    def check_door_interactions(self, player: Player) -> None:
        """Check for door interactions and room transitions."""
        current_room = self.map_manager.get_current_room()
        if not current_room:
            return
            
        player_tile_x = int(player.x // self.game.settings.TILE_SIZE)
        player_tile_y = int(player.y // self.game.settings.TILE_SIZE)
        
        tile = current_room.get_tile(player_tile_x, player_tile_y)
        if tile and tile.tile_type.startswith("door"):
            # Find which direction leads where
            for direction, target_room in current_room.connections.items():
                if target_room and target_room != "outside":
                    # Check if player is moving towards door
                    if pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_Z):
                        self._transition_to_room(target_room)
                        self.game.audio_manager.play_sound("door_open")
                        break
                        
    def _transition_to_room(self, room_id: str) -> None:
        """Transition player to a new room."""
        if room_id in self.map_manager.rooms:
            self.map_manager.set_current_room(room_id)
            self.game.player.current_room = room_id
            
            # Position player at entrance of new room
            new_room = self.map_manager.get_room(room_id)
            if new_room:
                # Find a good spawn point (usually near door)
                player = self.game.player
                player.x = new_room.width * self.game.settings.TILE_SIZE // 2
                player.y = new_room.height * self.game.settings.TILE_SIZE // 2
                
    def reset(self) -> None:
        """Reset school state."""
        self.map_manager.current_room = "entrance"
        self.game.player.current_room = "entrance"
        for npc in self.npcs.values():
            npc.state = npc.__class__.__dict__.get('IDLE', type(npc).IDLE if hasattr(type(npc), 'IDLE') else type('S', (), {'IDLE': 'idle'})()).IDLE if hasattr(npc, 'state') else 'idle'
            from game.npc import NPCState
            npc.state = NPCState.IDLE
            
    def to_dict(self) -> Dict[str, Any]:
        """Convert school state to dictionary."""
        return {
            "map": self.map_manager.to_dict(),
            "npcs": {k: v.to_dict() for k, v in self.npcs.items()}
        }
        
    def load_from_dict(self, data: Dict[str, Any]) -> None:
        """Load school state from dictionary."""
        if "map" in data:
            self.map_manager.load_from_dict(data["map"])
        if "npcs" in data:
            for npc_id, npc_data in data["npcs"].items():
                if npc_id in self.npcs:
                    # Reload NPC state
                    npc = self.npcs[npc_id]
                    from game.npc import NPCState
                    npc.state = NPCState(npc_data.get("state", "idle"))
                    npc.given_quests = npc_data.get("given_quests", [])
