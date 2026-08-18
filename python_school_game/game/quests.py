"""
Quests module for managing game quests and objectives.
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
from enum import Enum


class QuestType(Enum):
    """Types of quests."""
    MAIN = "main"
    SIDE = "side"
    DAILY = "daily"
    TUTORIAL = "tutorial"


class QuestStatus(Enum):
    """Quest completion status."""
    NOT_STARTED = "not_started"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class QuestObjective:
    """A single objective within a quest."""
    objective_id: str
    description: str
    is_completed: bool = False
    required_count: int = 1
    current_count: int = 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "objective_id": self.objective_id,
            "description": self.description,
            "is_completed": self.is_completed,
            "required_count": self.required_count,
            "current_count": self.current_count
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "QuestObjective":
        """Load from dictionary."""
        return cls(**data)


@dataclass
class Quest:
    """Represents a quest in the game."""
    quest_id: str
    title: str
    description: str
    quest_type: QuestType = QuestType.SIDE
    status: QuestStatus = QuestStatus.NOT_STARTED
    objectives: List[QuestObjective] = field(default_factory=list)
    reward_xp: int = 50
    reward_items: List[str] = field(default_factory=list)
    giver_npc: Optional[str] = None
    requirements: List[str] = field(default_factory=list)  # Quest IDs that must be completed first
    dialogue_intro: str = ""
    dialogue_complete: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "quest_id": self.quest_id,
            "title": self.title,
            "description": self.description,
            "quest_type": self.quest_type.value,
            "status": self.status.value,
            "objectives": [o.to_dict() for o in self.objectives],
            "reward_xp": self.reward_xp,
            "reward_items": self.reward_items,
            "giver_npc": self.giver_npc,
            "requirements": self.requirements,
            "dialogue_intro": self.dialogue_intro,
            "dialogue_complete": self.dialogue_complete
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Quest":
        """Load from dictionary."""
        quest = cls(
            quest_id=data["quest_id"],
            title=data["title"],
            description=data["description"]
        )
        quest.quest_type = QuestType(data.get("quest_type", "side"))
        quest.status = QuestStatus(data.get("status", "not_started"))
        quest.objectives = [QuestObjective.from_dict(o) for o in data.get("objectives", [])]
        quest.reward_xp = data.get("reward_xp", 50)
        quest.reward_items = data.get("reward_items", [])
        quest.giver_npc = data.get("giver_npc")
        quest.requirements = data.get("requirements", [])
        quest.dialogue_intro = data.get("dialogue_intro", "")
        quest.dialogue_complete = data.get("dialogue_complete", "")
        return quest


class QuestManager:
    """Manages all quests in the game."""
    
    def __init__(self, game):
        """Initialize the quest manager."""
        self.game = game
        self.quests: Dict[str, Quest] = {}
        self.active_quests: List[str] = []
        self.completed_quests: List[str] = []
        
        # Create default quests
        self._create_default_quests()
        
    def _create_default_quests(self) -> None:
        """Create default quests for the game."""
        
        # Tutorial quest
        tutorial_quest = Quest(
            quest_id="tutorial_start",
            title="Первый день в школе",
            description="Познакомься со школой и найди кабинет информатики.",
            quest_type=QuestType.TUTORIAL,
            status=QuestStatus.ACTIVE,
            reward_xp=25,
            dialogue_intro="Добро пожаловать в нашу школу! Тебе нужно найти кабинет информатики.",
            dialogue_complete="Отлично! Теперь ты знаешь где проходят уроки программирования."
        )
        tutorial_quest.objectives = [
            QuestObjective(
                objective_id="find_informatics",
                description="Найди кабинет информатики",
                required_count=1
            ),
            QuestObjective(
                objective_id="meet_teacher",
                description="Познакомься с учителем информатики",
                required_count=1
            )
        ]
        self.quests["tutorial_start"] = tutorial_quest
        self.active_quests.append("tutorial_start")
        
        # First lesson quest
        lesson_quest = Quest(
            quest_id="first_lesson",
            title="Твой первый урок Python",
            description="Пройди первый урок по функции print().",
            quest_type=QuestType.MAIN,
            status=QuestStatus.NOT_STARTED,
            requirements=["tutorial_start"],
            reward_xp=100,
            dialogue_intro="Готов начать изучать Python? Первый урок о выводе данных.",
            dialogue_complete="Молодец! Ты освоил функцию print()."
        )
        lesson_quest.objectives = [
            QuestObjective(
                objective_id="complete_print_lesson",
                description="Заверши урок по print()",
                required_count=1
            )
        ]
        self.quests["first_lesson"] = lesson_quest
        
        # Side quest - help student
        help_quest = Quest(
            quest_id="help_student",
            title="Помощь однокласснику",
            description="Помоги Алексею разобраться с домашним заданием.",
            quest_type=QuestType.SIDE,
            status=QuestStatus.NOT_STARTED,
            requirements=["first_lesson"],
            reward_xp=50,
            reward_items=["notebook"],
            dialogue_intro="Привет! Я не понимаю как работают переменные...",
            dialogue_complete="Спасибо за помощь! Теперь я всё понял."
        )
        self.quests["help_student"] = help_quest
        
        # Collection quest
        collect_quest = Quest(
            quest_id="collect_books",
            title="Библиотечный долг",
            description="Верни просроченные книги в библиотеку.",
            quest_type=QuestType.SIDE,
            status=QuestStatus.NOT_STARTED,
            reward_xp=75,
            reward_items=["library_card"],
            dialogue_intro="У нас есть должники! Найди и верни книги.",
            dialogue_complete="Спасибо! Книги возвращены."
        )
        collect_quest.objectives = [
            QuestObjective(
                objective_id="find_book_1",
                description="Найди книгу 'Python для начинающих'",
                required_count=1
            ),
            QuestObjective(
                objective_id="return_books",
                description="Верни книги в библиотеку",
                required_count=1
            )
        ]
        self.quests["collect_books"] = collect_quest
        
        # Main story quest
        main_quest = Quest(
            quest_id="python_master",
            title="Мастер Python",
            description="Изучи все темы Python и стань мастером программирования.",
            quest_type=QuestType.MAIN,
            status=QuestStatus.NOT_STARTED,
            requirements=["first_lesson"],
            reward_xp=500,
            reward_items=["diploma"],
            dialogue_intro="Путь к мастерству долог, но ты справишься!",
            dialogue_complete="Поздравляю! Ты настоящий программист!"
        )
        main_quest.objectives = [
            QuestObjective(
                objective_id="complete_all_lessons",
                description="Заверши все уроки",
                required_count=15
            ),
            QuestObjective(
                objective_id="final_project",
                description="Создай финальный проект",
                required_count=1
            )
        ]
        self.quests["python_master"] = main_quest
        
    def get_quest(self, quest_id: str) -> Optional[Quest]:
        """Get a quest by ID."""
        return self.quests.get(quest_id)
        
    def start_quest(self, quest_id: str) -> bool:
        """Start a quest."""
        quest = self.get_quest(quest_id)
        if not quest:
            return False
            
        # Check requirements
        for req in quest.requirements:
            if req not in self.completed_quests:
                return False
                
        quest.status = QuestStatus.ACTIVE
        if quest_id not in self.active_quests:
            self.active_quests.append(quest_id)
            
        self.game.player.start_quest(quest_id)
        return True
        
    def complete_objective(self, quest_id: str, objective_id: str) -> bool:
        """Mark an objective as completed."""
        quest = self.get_quest(quest_id)
        if not quest or quest.status != QuestStatus.ACTIVE:
            return False
            
        for obj in quest.objectives:
            if obj.objective_id == objective_id:
                obj.is_completed = True
                obj.current_count = obj.required_count
                return True
                
        return False
        
    def progress_objective(self, quest_id: str, objective_id: str, amount: int = 1) -> bool:
        """Progress an objective."""
        quest = self.get_quest(quest_id)
        if not quest or quest.status != QuestStatus.ACTIVE:
            return False
            
        for obj in quest.objectives:
            if obj.objective_id == objective_id:
                obj.current_count += amount
                if obj.current_count >= obj.required_count:
                    obj.is_completed = True
                    obj.current_count = obj.required_count
                return True
                
        return False
        
    def check_quest_completion(self, quest_id: str) -> bool:
        """Check if a quest is complete."""
        quest = self.get_quest(quest_id)
        if not quest or quest.status != QuestStatus.ACTIVE:
            return False
            
        all_complete = all(obj.is_completed for obj in quest.objectives)
        
        if all_complete:
            self.complete_quest(quest_id)
            return True
            
        return False
        
    def complete_quest(self, quest_id: str) -> bool:
        """Complete a quest and give rewards."""
        quest = self.get_quest(quest_id)
        if not quest:
            return False
            
        quest.status = QuestStatus.COMPLETED
        
        if quest_id in self.active_quests:
            self.active_quests.remove(quest_id)
        self.completed_quests.append(quest_id)
        
        # Give rewards
        self.game.player.gain_experience(quest.reward_xp)
        for item in quest.reward_items:
            self.game.player.add_item(item)
            
        self.game.player.complete_quest(quest_id)
        self.game.ui_manager.show_notification(f"Задание выполнено: {quest.title}!", 10)
        
        return True
        
    def get_active_quests(self) -> List[Quest]:
        """Get all active quests."""
        return [self.quests[qid] for qid in self.active_quests if qid in self.quests]
        
    def get_available_quests(self) -> List[Quest]:
        """Get quests that can be started."""
        available = []
        for quest_id, quest in self.quests.items():
            if quest.status == QuestStatus.NOT_STARTED:
                # Check requirements
                reqs_met = all(req in self.completed_quests for req in quest.requirements)
                if reqs_met:
                    available.append(quest)
        return available
        
    def to_dict(self) -> Dict[str, Any]:
        """Save quest state to dictionary."""
        return {
            "quests": {k: v.to_dict() for k, v in self.quests.items()},
            "active_quests": self.active_quests,
            "completed_quests": self.completed_quests
        }
        
    def load_from_dict(self, data: Dict[str, Any]) -> None:
        """Load quest state from dictionary."""
        self.active_quests = data.get("active_quests", [])
        self.completed_quests = data.get("completed_quests", [])
        
        quests_data = data.get("quests", {})
        for quest_id, quest_data in quests_data.items():
            if quest_id in self.quests:
                loaded_quest = Quest.from_dict(quest_data)
                self.quests[quest_id] = loaded_quest
