"""
NPC (Non-Player Character) module for teachers, students, and staff.
"""

import pyxel
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field
from enum import Enum


class NPCType(Enum):
    """Types of NPCs in the game."""
    TEACHER = "teacher"
    STUDENT = "student"
    STAFF = "staff"
    DIRECTOR = "director"


class NPCState(Enum):
    """NPC behavior states."""
    IDLE = "idle"
    TALKING = "talking"
    MOVING = "moving"
    TEACHING = "teaching"


@dataclass
class DialogueNode:
    """A single node in a dialogue tree."""
    text: str
    speaker: str
    next_nodes: Dict[str, "DialogueNode"] = field(default_factory=dict)
    choices: List[str] = field(default_factory=list)
    action: Optional[str] = None  # Action to trigger when this node is reached
    requirements: List[str] = field(default_factory=list)  # Requirements to see this node
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for saving."""
        return {
            "text": self.text,
            "speaker": self.speaker,
            "choices": self.choices,
            "action": self.action,
            "requirements": self.requirements
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DialogueNode":
        """Load from dictionary."""
        return cls(
            text=data.get("text", ""),
            speaker=data.get("speaker", ""),
            choices=data.get("choices", []),
            action=data.get("action"),
            requirements=data.get("requirements", [])
        )


@dataclass
class QuestData:
    """Quest information."""
    quest_id: str
    title: str
    description: str
    objectives: List[str] = field(default_factory=list)
    completed_objectives: List[str] = field(default_factory=list)
    reward_xp: int = 50
    reward_item: Optional[str] = None
    is_completed: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "quest_id": self.quest_id,
            "title": self.title,
            "description": self.description,
            "objectives": self.objectives,
            "completed_objectives": self.completed_objectives,
            "reward_xp": self.reward_xp,
            "reward_item": self.reward_item,
            "is_completed": self.is_completed
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "QuestData":
        """Load from dictionary."""
        return cls(**data)


class NPC:
    """Non-Player Character class."""
    
    def __init__(self, npc_id: str, npc_type: NPCType, name: str,
                 x: float, y: float, room: str):
        """Initialize an NPC."""
        self.npc_id = npc_id
        self.npc_type = npc_type
        self.name = name
        self.x = x
        self.y = y
        self.room = room
        
        # Appearance
        if npc_type == NPCType.TEACHER or npc_type == NPCType.DIRECTOR:
            self.color = 4  # Brown
            self.sprite_name = "teacher_down"
        elif npc_type == NPCType.STUDENT:
            self.color = 11  # Light green
            self.sprite_name = "student_down"
        else:
            self.color = 6  # Light purple
            self.sprite_name = "teacher_down"
            
        # State
        self.state = NPCState.IDLE
        self.direction = "down"
        self.move_timer = 0
        
        # Dialogue
        self.dialogue_tree: Optional[Dict[str, DialogueNode]] = None
        self.current_dialogue: Optional[str] = None
        
        # Quests
        self.quests: Dict[str, QuestData] = {}
        self.given_quests: List[str] = []
        
        # Schedule (for future expansion)
        self.schedule: Dict[str, str] = {}  # time -> location
        
        # Initialize default dialogues
        self._setup_default_dialogue()
        
    def _setup_default_dialogue(self) -> None:
        """Setup default dialogue based on NPC type."""
        if self.npc_type == NPCType.TEACHER:
            self.dialogue_tree = self._create_teacher_dialogue()
        elif self.npc_type == NPCType.STUDENT:
            self.dialogue_tree = self._create_student_dialogue()
        elif self.npc_type == NPCType.DIRECTOR:
            self.dialogue_tree = self._create_director_dialogue()
        else:
            self.dialogue_tree = self._create_staff_dialogue()
            
    def _create_teacher_dialogue(self) -> Dict[str, DialogueNode]:
        """Create teacher dialogue tree."""
        nodes = {
            "greeting": DialogueNode(
                text=f"Здравствуйте! Я {self.name}, ваш учитель.",
                speaker=self.name,
                choices=["start_lesson", "ask_help", "goodbye"],
                next_nodes={}
            ),
            "start_lesson": DialogueNode(
                text="Готов начать урок по Python? Выбери тему из журнала.",
                speaker=self.name,
                choices=["back"],
                action="start_lesson"
            ),
            "ask_help": DialogueNode(
                text="Если у тебя есть вопросы по коду, я помогу разобраться!",
                speaker=self.name,
                choices=["back"]
            ),
            "goodbye": DialogueNode(
                text="Удачи в учёбе! Заходи ещё.",
                speaker=self.name,
                choices=[]
            ),
            "back": DialogueNode(
                text="Что ещё ты хочешь узнать?",
                speaker=self.name,
                choices=["start_lesson", "ask_help", "goodbye"]
            )
        }
        
        # Link nodes
        nodes["greeting"].next_nodes = {
            "start_lesson": nodes["start_lesson"],
            "ask_help": nodes["ask_help"],
            "goodbye": nodes["goodbye"]
        }
        nodes["start_lesson"].next_nodes = {"back": nodes["back"]}
        nodes["ask_help"].next_nodes = {"back": nodes["back"]}
        nodes["back"].next_nodes = {
            "start_lesson": nodes["start_lesson"],
            "ask_help": nodes["ask_help"],
            "goodbye": nodes["goodbye"]
        }
        
        return nodes
        
    def _create_student_dialogue(self) -> Dict[str, DialogueNode]:
        """Create student dialogue tree."""
        nodes = {
            "greeting": DialogueNode(
                text=f"Привет! Я {self.name}. Как учёба?",
                speaker=self.name,
                choices=["talk_school", "talk_python", "goodbye"],
                next_nodes={}
            ),
            "talk_school": DialogueNode(
                text="Школа нормальная, но уроки иногда сложные...",
                speaker=self.name,
                choices=["back"]
            ),
            "talk_python": DialogueNode(
                text="Python - это круто! Я только начал учить, но уже нравится.",
                speaker=self.name,
                choices=["back"]
            ),
            "goodbye": DialogueNode(
                text="Пока! Увидимся на перемене.",
                speaker=self.name,
                choices=[]
            ),
            "back": DialogueNode(
                text="О чём ещё поболтаем?",
                speaker=self.name,
                choices=["talk_school", "talk_python", "goodbye"]
            )
        }
        
        nodes["greeting"].next_nodes = {
            "talk_school": nodes["talk_school"],
            "talk_python": nodes["talk_python"],
            "goodbye": nodes["goodbye"]
        }
        nodes["talk_school"].next_nodes = {"back": nodes["back"]}
        nodes["talk_python"].next_nodes = {"back": nodes["back"]}
        nodes["back"].next_nodes = {
            "talk_school": nodes["talk_school"],
            "talk_python": nodes["talk_python"],
            "goodbye": nodes["goodbye"]
        }
        
        return nodes
        
    def _create_director_dialogue(self) -> Dict[str, DialogueNode]:
        """Create director dialogue tree."""
        nodes = {
            "greeting": DialogueNode(
                text=f"Добрый день. Я директор школы, {self.name}.",
                speaker=self.name,
                choices=["about_school", "goodbye"],
                next_nodes={}
            ),
            "about_school": DialogueNode(
                text="Наша школа гордится успехами учеников в программировании. Учись хорошо!",
                speaker=self.name,
                choices=["back"]
            ),
            "goodbye": DialogueNode(
                text="До свидания. Жду от тебя хороших результатов.",
                speaker=self.name,
                choices=[]
            ),
            "back": DialogueNode(
                text="Есть ли ещё вопросы?",
                speaker=self.name,
                choices=["about_school", "goodbye"]
            )
        }
        
        nodes["greeting"].next_nodes = {
            "about_school": nodes["about_school"],
            "goodbye": nodes["goodbye"]
        }
        nodes["about_school"].next_nodes = {"back": nodes["back"]}
        nodes["back"].next_nodes = {
            "about_school": nodes["about_school"],
            "goodbye": nodes["goodbye"]
        }
        
        return nodes
        
    def _create_staff_dialogue(self) -> Dict[str, DialogueNode]:
        """Create staff dialogue tree."""
        nodes = {
            "greeting": DialogueNode(
                text=f"Приветствую! Я {self.name}, работаю здесь.",
                speaker=self.name,
                choices=["ask_info", "goodbye"],
                next_nodes={}
            ),
            "ask_info": DialogueNode(
                text="Если заблудился, посмотри на карту школы.",
                speaker=self.name,
                choices=["back"]
            ),
            "goodbye": DialogueNode(
                text="Всего доброго!",
                speaker=self.name,
                choices=[]
            ),
            "back": DialogueNode(
                text="Чем ещё могу помочь?",
                speaker=self.name,
                choices=["ask_info", "goodbye"]
            )
        }
        
        nodes["greeting"].next_nodes = {
            "ask_info": nodes["ask_info"],
            "goodbye": nodes["goodbye"]
        }
        nodes["ask_info"].next_nodes = {"back": nodes["back"]}
        nodes["back"].next_nodes = {
            "ask_info": nodes["ask_info"],
            "goodbye": nodes["goodbye"]
        }
        
        return nodes
        
    def update(self) -> None:
        """Update NPC state."""
        if self.state == NPCState.IDLE:
            self._update_idle()
            
    def _update_idle(self) -> None:
        """Update idle behavior - occasional movement."""
        self.move_timer += 1
        if self.move_timer > 120:  # Every 4 seconds approximately
            self.move_timer = 0
            # Small random movement
            if pyxel.rndf() < 0.3:
                self.state = NPCState.MOVING
                
    def draw(self) -> None:
        """Draw the NPC."""
        # Draw NPC as a colored rectangle
        pyxel.rect(
            int(self.x),
            int(self.y),
            7,  # NPC_WIDTH
            7,  # NPC_HEIGHT
            self.color
        )
        
        # Draw direction indicator
        eye_offset_y = 1 if self.direction == "down" else 0
        pyxel.pset(int(self.x) + 2, int(self.y) + 2 + eye_offset_y, 0)
        pyxel.pset(int(self.x) + 4, int(self.y) + 2 + eye_offset_y, 0)
        
        # Draw name tag if close to player
        # This would be handled by the school manager
        
    def start_conversation(self) -> Optional[DialogueNode]:
        """Start conversation with this NPC."""
        self.state = NPCState.TALKING
        if self.dialogue_tree and "greeting" in self.dialogue_tree:
            return self.dialogue_tree["greeting"]
        return None
        
    def end_conversation(self) -> None:
        """End conversation."""
        self.state = NPCState.IDLE
        self.current_dialogue = None
        
    def give_quest(self, quest_id: str) -> Optional[QuestData]:
        """Give a quest to the player."""
        if quest_id in self.quests and quest_id not in self.given_quests:
            self.given_quests.append(quest_id)
            return self.quests[quest_id]
        return None
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert NPC to dictionary for saving."""
        return {
            "npc_id": self.npc_id,
            "npc_type": self.npc_type.value,
            "name": self.name,
            "x": self.x,
            "y": self.y,
            "room": self.room,
            "state": self.state.value,
            "given_quests": self.given_quests
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any], game) -> "NPC":
        """Load NPC from dictionary."""
        npc = cls(
            npc_id=data["npc_id"],
            npc_type=NPCType(data["npc_type"]),
            name=data["name"],
            x=data["x"],
            y=data["y"],
            room=data["room"]
        )
        npc.state = NPCState(data.get("state", "idle"))
        npc.given_quests = data.get("given_quests", [])
        return npc
