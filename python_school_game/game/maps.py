"""
Maps module defining all school areas and their layouts.
"""

from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field


@dataclass
class Tile:
    """Represents a single tile in the map."""
    x: int
    y: int
    tile_type: str
    walkable: bool = True
    interactable: bool = False
    interaction_text: str = ""
    destination: Optional[str] = None  # For doors/transitions
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "x": self.x,
            "y": self.y,
            "tile_type": self.tile_type,
            "walkable": self.walkable,
            "interactable": self.interactable,
            "interaction_text": self.interaction_text,
            "destination": self.destination
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Tile":
        """Load from dictionary."""
        return cls(**data)


@dataclass
class Room:
    """Represents a room/area in the school."""
    room_id: str
    name: str
    description: str
    width: int
    height: int
    tiles: Dict[Tuple[int, int], Tile] = field(default_factory=dict)
    connections: Dict[str, str] = field(default_factory=dict)  # direction -> room_id
    npcs: List[str] = field(default_factory=list)  # NPC IDs
    items: List[str] = field(default_factory=list)
    is_locked: bool = False
    unlock_requirement: Optional[str] = None
    
    def get_tile(self, x: int, y: int) -> Optional[Tile]:
        """Get tile at position."""
        return self.tiles.get((x, y))
        
    def set_tile(self, x: int, y: int, tile: Tile) -> None:
        """Set tile at position."""
        self.tiles[(x, y)] = tile
        
    def is_walkable(self, x: int, y: int) -> bool:
        """Check if position is walkable."""
        tile = self.get_tile(x, y)
        return tile.walkable if tile else False
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "room_id": self.room_id,
            "name": self.name,
            "description": self.description,
            "width": self.width,
            "height": self.height,
            "tiles": {str(k): v.to_dict() for k, v in self.tiles.items()},
            "connections": self.connections,
            "npcs": self.npcs,
            "items": self.items,
            "is_locked": self.is_locked,
            "unlock_requirement": self.unlock_requirement
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Room":
        """Load from dictionary."""
        room = cls(
            room_id=data["room_id"],
            name=data["name"],
            description=data["description"],
            width=data["width"],
            height=data["height"]
        )
        room.connections = data.get("connections", {})
        room.npcs = data.get("npcs", [])
        room.items = data.get("items", [])
        room.is_locked = data.get("is_locked", False)
        room.unlock_requirement = data.get("unlock_requirement")
        
        # Load tiles
        tiles_data = data.get("tiles", {})
        for key, tile_data in tiles_data.items():
            # Parse tuple key from string
            x, y = eval(key)
            room.tiles[(x, y)] = Tile.from_dict(tile_data)
            
        return room


class MapManager:
    """Manages all maps and rooms in the school."""
    
    def __init__(self):
        """Initialize the map manager."""
        self.rooms: Dict[str, Room] = {}
        self.current_room: Optional[str] = None
        self._create_all_rooms()
        
    def _create_all_rooms(self) -> None:
        """Create all rooms in the school."""
        self._create_entrance()
        self._create_hallway_1f()
        self._create_classroom_informatics()
        self._create_classroom_math()
        self._create_classroom_russian()
        self._create_library()
        self._create_cafeteria()
        self._create_gym()
        self._create_director_office()
        self._create_teachers_lounge()
        self._create_stairs_1f()
        self._create_hallway_2f()
        self._create_stairs_2f()
        self._create_balcony()
        
    def _create_entrance(self) -> None:
        """Create the school entrance."""
        room = Room(
            room_id="entrance",
            name="Вход в школу",
            description="Главный вход школы. Здесь висит расписание и доска почёта.",
            width=32,
            height=24
        )
        
        # Create floor
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                # Walls around edges
                if x == 0 or x == room.width - 1:
                    tile_type = "wall"
                    walkable = False
                elif y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                # Entrance door (bottom center)
                if y == room.height - 1 and 14 <= x <= 17:
                    tile_type = "door_exit"
                    walkable = True
                    room.connections["exit"] = "outside"
                    
                # Door to hallway (top center)
                if y == 1 and 14 <= x <= 17:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_1f"
                    
                # Coat check area
                if 5 <= x <= 8 and 18 <= y <= 22:
                    tile_type = "counter"
                    walkable = False
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["entrance"] = room
        
    def _create_hallway_1f(self) -> None:
        """Create first floor hallway."""
        room = Room(
            room_id="hallway_1f",
            name="Коридор (1 этаж)",
            description="Длинный коридор первого этажа. Слышен звон с уроков.",
            width=48,
            height=16
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                # Outer walls
                if y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                # Left wall with windows
                if x == 0 and 4 <= y <= 11:
                    tile_type = "window"
                    walkable = False
                elif x == 0:
                    tile_type = "wall"
                    walkable = False
                    
                # Right end - stairs
                if x == room.width - 1:
                    if 6 <= y <= 9:
                        tile_type = "stairs"
                        walkable = True
                        room.connections["east"] = "stairs_1f"
                    else:
                        tile_type = "wall"
                        walkable = False
                        
                # Doors to classrooms
                if x == 10 and 2 <= y <= 4:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_informatics"] = "classroom_informatics"
                elif x == 20 and 2 <= y <= 4:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_math"] = "classroom_math"
                elif x == 30 and 2 <= y <= 4:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_russian"] = "classroom_russian"
                elif x == 40 and 2 <= y <= 4:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_library"] = "library"
                    
                # Door back to entrance
                if x == 24 and y == room.height - 1:
                    tile_type = "door"
                    walkable = True
                    room.connections["south"] = "entrance"
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["hallway_1f"] = room
        
    def _create_classroom_informatics(self) -> None:
        """Create informatics classroom (main lesson room)."""
        room = Room(
            room_id="classroom_informatics",
            name="Кабинет информатики",
            description="Кабинет с компьютерами. Здесь проходят уроки Python.",
            width=24,
            height=20
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                # Walls
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                # Door
                if y == room.height - 1 and 10 <= x <= 13:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_1f"
                    
                # Teacher's desk at front
                if 10 <= x <= 13 and 2 <= y <= 4:
                    tile_type = "desk"
                    walkable = False
                    
                # Blackboard
                if 6 <= x <= 17 and y == 1:
                    tile_type = "blackboard"
                    walkable = False
                    
                # Computer rows
                for row in range(3):
                    for col in range(4):
                        cx = 4 + col * 5
                        cy = 8 + row * 3
                        if cx < room.width - 1 and cy < room.height - 1:
                            room.set_tile(cx, cy, Tile(cx, cy, "computer", False))
                            room.set_tile(cx, cy + 1, Tile(cx, cy + 1, "chair", True))
                            
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["classroom_informatics"] = room
        
    def _create_classroom_math(self) -> None:
        """Create mathematics classroom."""
        room = Room(
            room_id="classroom_math",
            name="Кабинет математики",
            description="Кабинет с формулами на стенах и большой доской.",
            width=24,
            height=20
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if y == room.height - 1 and 10 <= x <= 13:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_1f"
                    
                if 10 <= x <= 13 and 2 <= y <= 4:
                    tile_type = "desk"
                    walkable = False
                    
                if 6 <= x <= 17 and y == 1:
                    tile_type = "blackboard"
                    walkable = False
                    
                # Desks arrangement
                for row in range(4):
                    for col in range(3):
                        dx = 5 + col * 6
                        dy = 8 + row * 2
                        if dx < room.width - 1 and dy < room.height - 1:
                            room.set_tile(dx, dy, Tile(dx, dy, "desk", False))
                            room.set_tile(dx, dy + 1, Tile(dx, dy + 1, "chair", True))
                            
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["classroom_math"] = room
        
    def _create_classroom_russian(self) -> None:
        """Create Russian language classroom."""
        room = Room(
            room_id="classroom_russian",
            name="Кабинет русского языка",
            description="Кабинет с портретами писателей и книжными шкафами.",
            width=24,
            height=20
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if y == room.height - 1 and 10 <= x <= 13:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_1f"
                    
                if 10 <= x <= 13 and 2 <= y <= 4:
                    tile_type = "desk"
                    walkable = False
                    
                if 6 <= x <= 17 and y == 1:
                    tile_type = "blackboard"
                    walkable = False
                    
                # Bookshelves
                if x == 2 and 6 <= y <= 15:
                    tile_type = "bookshelf"
                    walkable = False
                if x == room.width - 3 and 6 <= y <= 15:
                    tile_type = "bookshelf"
                    walkable = False
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["classroom_russian"] = room
        
    def _create_library(self) -> None:
        """Create school library."""
        room = Room(
            room_id="library",
            name="Библиотека",
            description="Тихое место с книгами. Можно найти полезные материалы по программированию.",
            width=28,
            height=22
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if y == room.height - 1 and 12 <= x <= 15:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_1f"
                    
                # Bookshelves rows
                for shelf_x in [4, 10, 16, 22]:
                    if 4 <= y <= 18:
                        room.set_tile(shelf_x, y, Tile(shelf_x, y, "bookshelf", False))
                        
                # Reading tables
                for tx in [8, 18]:
                    for ty in [10, 15]:
                        room.set_tile(tx, ty, Tile(tx, ty, "table", False))
                        room.set_tile(tx + 1, ty, Tile(tx + 1, ty, "table", False))
                        
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["library"] = room
        
    def _create_cafeteria(self) -> None:
        """Create school cafeteria."""
        room = Room(
            room_id="cafeteria",
            name="Столовая",
            description="Место где можно перекусить на перемене.",
            width=32,
            height=24
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if x == room.width - 1 and 10 <= y <= 13:
                    tile_type = "door"
                    walkable = True
                    room.connections["west"] = "hallway_1f"
                    
                # Food counter
                for cx in range(4, 15):
                    if cy := 4:
                        room.set_tile(cx, cy, Tile(cx, cy, "counter", False))
                        
                # Tables
                for tx in [8, 16, 24]:
                    for ty in [10, 16]:
                        room.set_tile(tx, ty, Tile(tx, ty, "table", False))
                        room.set_tile(tx + 1, ty, Tile(tx + 1, ty, "table", False))
                        room.set_tile(tx, ty + 1, Tile(tx, ty + 1, "table", False))
                        room.set_tile(tx + 1, ty + 1, Tile(tx + 1, ty + 1, "table", False))
                        
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["cafeteria"] = room
        
    def _create_gym(self) -> None:
        """Create gymnasium."""
        room = Room(
            room_id="gym",
            name="Спортзал",
            description="Большой зал для физкультуры с баскетбольными кольцами.",
            width=40,
            height=28
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor_gym"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if x == room.width - 1 and 12 <= y <= 15:
                    tile_type = "door"
                    walkable = True
                    room.connections["west"] = "hallway_1f"
                    
                # Basketball court lines
                if y == room.height // 2:
                    tile_type = "court_line"
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["gym"] = room
        
    def _create_director_office(self) -> None:
        """Create director's office."""
        room = Room(
            room_id="director_office",
            name="Кабинет директора",
            description="Кабинет директора школы. Вход только по приглашению.",
            width=20,
            height=16
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if y == room.height - 1 and 8 <= x <= 11:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_2f"
                    
                # Director's desk
                for dx in range(8, 13):
                    for dy in range(3, 6):
                        room.set_tile(dx, dy, Tile(dx, dy, "desk", False))
                        
                # Bookshelves
                for by in range(4, 12):
                    room.set_tile(2, by, Tile(2, by, "bookshelf", False))
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["director_office"] = room
        
    def _create_teachers_lounge(self) -> None:
        """Create teachers' lounge."""
        room = Room(
            room_id="teachers_lounge",
            name="Учительская",
            description="Комната отдыха учителей.",
            width=24,
            height=18
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if y == room.height - 1 and 10 <= x <= 13:
                    tile_type = "door"
                    walkable = True
                    room.connections["north"] = "hallway_2f"
                    
                # Tables and chairs
                for tx in [6, 16]:
                    for ty in [6, 12]:
                        room.set_tile(tx, ty, Tile(tx, ty, "table", False))
                        
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["teachers_lounge"] = room
        
    def _create_stairs_1f(self) -> None:
        """Create stairs from 1st to 2nd floor."""
        room = Room(
            room_id="stairs_1f",
            name="Лестница (1→2)",
            description="Лестница на второй этаж.",
            width=16,
            height=12
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "stairs"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if x == room.width - 1 and 5 <= y <= 6:
                    tile_type = "door"
                    walkable = True
                    room.connections["east"] = "hallway_1f"
                    
                if x == 0 and 5 <= y <= 6:
                    tile_type = "door"
                    walkable = True
                    room.connections["west"] = "stairs_2f"
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["stairs_1f"] = room
        
    def _create_hallway_2f(self) -> None:
        """Create second floor hallway."""
        room = Room(
            room_id="hallway_2f",
            name="Коридор (2 этаж)",
            description="Коридор второго этажа. Отсюда виден первый этаж через перила.",
            width=48,
            height=16
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if x == 0:
                    tile_type = "railing"
                    walkable = False
                    
                if x == room.width - 1:
                    if 6 <= y <= 9:
                        tile_type = "stairs"
                        walkable = True
                        room.connections["east"] = "stairs_2f"
                    else:
                        tile_type = "wall"
                        walkable = False
                        
                # Doors
                if x == 10 and 12 <= y <= 14:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_director"] = "director_office"
                elif x == 25 and 12 <= y <= 14:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_teachers"] = "teachers_lounge"
                elif x == 40 and 12 <= y <= 14:
                    tile_type = "door"
                    walkable = True
                    room.connections["south_balcony"] = "balcony"
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["hallway_2f"] = room
        
    def _create_stairs_2f(self) -> None:
        """Create stairs landing on 2nd floor."""
        room = Room(
            room_id="stairs_2f",
            name="Лестничная площадка (2 этаж)",
            description="Площадка второго этажа.",
            width=16,
            height=12
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if x == 0 or x == room.width - 1 or y == 0 or y == room.height - 1:
                    tile_type = "wall"
                    walkable = False
                    
                if x == 0 and 5 <= y <= 6:
                    tile_type = "door"
                    walkable = True
                    room.connections["west"] = "hallway_2f"
                    
                if x == room.width - 1 and 5 <= y <= 6:
                    tile_type = "door"
                    walkable = True
                    room.connections["east"] = "balcony"
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["stairs_2f"] = room
        
    def _create_balcony(self) -> None:
        """Create school balcony."""
        room = Room(
            room_id="balcony",
            name="Балкон",
            description="Балкон со видом на школьный двор.",
            width=20,
            height=14
        )
        
        for x in range(room.width):
            for y in range(room.height):
                tile_type = "floor"
                walkable = True
                
                if y == 0:
                    tile_type = "wall"
                    walkable = False
                    
                if x == 0 or x == room.width - 1:
                    tile_type = "railing"
                    walkable = False
                    
                if y == room.height - 1 and 8 <= x <= 11:
                    tile_type = "door"
                    walkable = True
                    room.connections["south"] = "stairs_2f"
                    
                room.set_tile(x, y, Tile(x, y, tile_type, walkable))
                
        self.rooms["balcony"] = room
        
    def get_room(self, room_id: str) -> Optional[Room]:
        """Get a room by ID."""
        return self.rooms.get(room_id)
        
    def get_current_room(self) -> Optional[Room]:
        """Get the current room."""
        if self.current_room:
            return self.rooms.get(self.current_room)
        return None
        
    def set_current_room(self, room_id: str) -> None:
        """Set the current room."""
        if room_id in self.rooms:
            self.current_room = room_id
            
    def get_connection(self, room_id: str, direction: str) -> Optional[str]:
        """Get connected room in a direction."""
        room = self.rooms.get(room_id)
        if room:
            return room.connections.get(direction)
        return None
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for saving."""
        return {
            "rooms": {k: v.to_dict() for k, v in self.rooms.items()},
            "current_room": self.current_room
        }
        
    def load_from_dict(self, data: Dict[str, Any]) -> None:
        """Load from dictionary."""
        self.current_room = data.get("current_room")
        rooms_data = data.get("rooms", {})
        for room_id, room_data in rooms_data.items():
            if room_id in self.rooms:
                # Update existing room
                loaded_room = Room.from_dict(room_data)
                self.rooms[room_id] = loaded_room
