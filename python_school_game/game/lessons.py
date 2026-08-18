"""
Lessons manager handling Python programming lessons and mini-games.
Contains all lesson content, exercises, and educational mini-games.
"""

import pyxel
from typing import Dict, Any, Optional, List, Tuple
from dataclasses import dataclass, field


@dataclass
class LessonTopic:
    """Represents a single lesson topic."""
    topic_id: str
    title: str
    description: str
    theory: str
    examples: List[str] = field(default_factory=list)
    exercises: List[Dict[str, Any]] = field(default_factory=list)
    minigame_type: str = "code_assemble"
    required_for_next: bool = True
    xp_reward: int = 100


@dataclass
class MiniGameState:
    """State for a mini-game session."""
    game_type: str
    current_question: int = 0
    score: int = 0
    total_questions: int = 5
    time_remaining: int = 60
    selected_answer: int = 0
    feedback: str = ""
    is_complete: bool = False


class LessonManager:
    """Manages all lessons and educational content."""
    
    def __init__(self, game):
        """Initialize the lesson manager."""
        self.game = game
        self.completed_lessons: List[str] = []
        self.current_lesson: Optional[str] = None
        self.lesson_progress: Dict[str, float] = {}  # topic_id -> progress percentage
        self.minigame_state: Optional[MiniGameState] = None
        
        # Define all lessons
        self.lessons: Dict[str, LessonTopic] = {}
        self._create_lessons()
        
    def _create_lessons(self) -> None:
        """Create all lesson topics in order."""
        
        # Lesson 1: print()
        self.lessons["print"] = LessonTopic(
            topic_id="print",
            title="Вывод данных: print()",
            description="Научись выводить текст на экран с помощью функции print()",
            theory="""Функция print() выводит текст на экран.

Синтаксис:
print("текст")

Примеры:
print("Привет, мир!")
print(42)
print("Мне", 10, "лет")""",
            examples=[
                'print("Hello, World!")',
                'print("Меня зовут Алекс")',
                'print(2 + 2)'
            ],
            exercises=[
                {
                    "type": "write_code",
                    "task": "Выведи на экран текст 'Привет, Python!'",
                    "expected": 'print("Привет, Python!")'
                },
                {
                    "type": "find_error",
                    "code": 'prnt("Hello")',
                    "error": "Неправильное имя функции"
                }
            ],
            minigame_type="code_assemble"
        )
        
        # Lesson 2: Comments
        self.lessons["comments"] = LessonTopic(
            topic_id="comments",
            title="Комментарии в коде",
            description="Узнай как добавлять комментарии к коду",
            theory="""Комментарии помогают понимать код.
В Python комментарий начинается с #

# Это комментарий
print("Hello")  # Комментарий после кода

Многострочный комментарий:
# Первая строка
# Вторая строка""",
            examples=[
                '# Это комментарий',
                'x = 5  # Присваиваем 5 переменной x',
                '# Вычисляем сумму\na = 1\nb = 2'
            ],
            exercises=[
                {
                    "type": "add_comment",
                    "task": "Добавь комментарий к коду",
                    "code": "x = 10"
                }
            ],
            minigame_type="find_error"
        )
        
        # Lesson 3: Variables
        self.lessons["variables"] = LessonTopic(
            topic_id="variables",
            title="Переменные",
            description="Научись создавать и использовать переменные",
            theory="""Переменная - это именованное хранилище данных.

Создание переменной:
имя = значение

Правила имён:
- Начинаются с буквы или _
- Содержат буквы, цифры, _
- Регистр важен (name ≠ Name)

Примеры:
name = "Алекс"
age = 12
score = 100""",
            examples=[
                'name = "Мария"',
                'age = 11',
                'height = 150.5'
            ],
            exercises=[
                {
                    "type": "create_variable",
                    "task": "Создай переменную name со своим именем",
                    "expected_pattern": r'name\s*=\s*"[^"]+"'
                }
            ],
            minigame_type="match_pairs"
        )
        
        # Lesson 4: Data Types
        self.lessons["types"] = LessonTopic(
            topic_id="types",
            title="Типы данных",
            description="Изучи основные типы данных в Python",
            theory="""Основные типы данных:

int - целые числа: 5, -10, 100
float - дробные числа: 3.14, -0.5
str - строки: "привет", 'мир'
bool - логические: True, False

Проверка типа:
type(5)  # <class 'int'>""",
            examples=[
                'age = 12  # int',
                'price = 99.99  # float',
                'name = "Alex"  # str',
                'is_student = True  # bool'
            ],
            exercises=[
                {
                    "type": "identify_type",
                    "task": "Определи тип значения",
                    "value": "42",
                    "answer": "int"
                }
            ],
            minigame_type="sort_types"
        )
        
        # Lesson 5: input()
        self.lessons["input"] = LessonTopic(
            topic_id="input",
            title="Ввод данных: input()",
            description="Научись получать данные от пользователя",
            theory="""Функция input() считывает ввод пользователя.

Синтаксис:
variable = input("Подсказка")

Всегда возвращает строку!

Для чисел нужно преобразование:
age = int(input("Сколько лет?"))
price = float(input("Цена: "))""",
            examples=[
                'name = input("Как тебя зовут? ")',
                'age = int(input("Твой возраст: "))',
                'height = float(input("Рост: "))'
            ],
            exercises=[
                {
                    "type": "write_code",
                    "task": "Запроси имя пользователя и сохрани в variable name",
                    "expected": 'name = input()'
                }
            ],
            minigame_type="code_assemble"
        )
        
        # Continue with more lessons...
        self._create_remaining_lessons()
        
    def _create_remaining_lessons(self) -> None:
        """Create remaining lessons."""
        lessons_data = [
            ("arithmetic", "Арифметика", "Изучи математические операции", "+, -, *, /, //, %, **"),
            ("if_else", "Условные операторы", "if, elif, else для ветвления кода", "if условие:\n    код\nelse:\n    код"),
            ("while", "Цикл while", "Повторяй код пока условие истинно", "while условие:\n    код"),
            ("for", "Цикл for", "Перебор элементов последовательности", "for i in range(5):\n    код"),
            ("range", "Функция range()", "Генерация числовых последовательностей", "range( start, stop, step)"),
            ("lists", "Списки", "Хранение наборов данных", "[1, 2, 3], list.append(), list[i]"),
            ("dicts", "Словари", "Ключ-значение пары", '{"key": "value"}'),
            ("functions", "Функции", "Создание своих функций", "def name():\n    код"),
            ("import", "Импорт модулей", "Использование чужих библиотек", "import math"),
            ("files", "Работа с файлами", "Чтение и запись файлов", "open(), read(), write()"),
            ("project", "Мини-проект", "Создай свою программу", "Объедини все знания")
        ]
        
        for lesson_id, title, desc, theory in lessons_data:
            self.lessons[lesson_id] = LessonTopic(
                topic_id=lesson_id,
                title=title,
                description=desc,
                theory=theory,
                examples=["Пример 1", "Пример 2"],
                exercises=[],
                minigame_type="quiz"
            )
            
    def reset(self) -> None:
        """Reset lesson progress."""
        self.completed_lessons = []
        self.current_lesson = None
        self.lesson_progress = {}
        self.minigame_state = None
        
    def start_lesson(self, lesson_id: str) -> bool:
        """Start a lesson."""
        if lesson_id not in self.lessons:
            return False
            
        self.current_lesson = lesson_id
        self.game.audio_manager.play_sound("lesson_start")
        
        if lesson_id not in self.lesson_progress:
            self.lesson_progress[lesson_id] = 0.0
            
        return True
        
    def update(self) -> None:
        """Update lesson state."""
        if not self.current_lesson:
            return
            
        # Handle lesson navigation input
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            self.game.return_to_school()
            
    def draw(self) -> None:
        """Draw the lesson screen."""
        if not self.current_lesson:
            return
            
        lesson = self.lessons.get(self.current_lesson)
        if not lesson:
            return
            
        # Background
        pyxel.cls(1)
        
        # Title bar
        pyxel.rect(0, 0, 256, 16, 4)
        pyxel.text(8, 4, lesson.title, 14)
        
        # Theory section
        pyxel.rect(8, 24, 240, 100, 0)
        pyxel.rectb(8, 24, 240, 100, 14)
        pyxel.text(12, 28, "Теория:", 10)
        
        # Wrap and display theory text
        lines = self._wrap_text(lesson.theory, 28)
        for i, line in enumerate(lines[:10]):
            pyxel.text(12, 40 + i * 10, line, 14)
            
        # Examples section
        pyxel.rect(8, 132, 240, 60, 0)
        pyxel.rectb(8, 132, 240, 60, 14)
        pyxel.text(12, 136, "Примеры:", 10)
        
        for i, example in enumerate(lesson.examples[:3]):
            pyxel.text(12, 148 + i * 10, example, 11)
            
        # Action buttons
        pyxel.rect(40, 200, 80, 20, 3)
        pyxel.text(50, 206, "НАЧАТЬ", 14)
        
        pyxel.rect(136, 200, 80, 20, 5)
        pyxel.text(146, 206, "НАЗАД", 14)
        
        # Check for button clicks
        if pyxel.btnp(pyxel.KEY_ENTER) or pyxel.btnp(pyxel.KEY_SPACE):
            self.start_minigame(lesson.minigame_type, {"lesson_id": self.current_lesson})
            
    def _wrap_text(self, text: str, max_width: int) -> List[str]:
        """Wrap text to fit within width."""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= max_width:
                current_line += (" " if current_line else "") + word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
                
        if current_line:
            lines.append(current_line)
            
        return lines
        
    def start_minigame(self, game_type: str, lesson_data: dict) -> None:
        """Start a mini-game for the lesson."""
        self.minigame_state = MiniGameState(
            game_type=game_type,
            total_questions=self._get_questions_count(game_type)
        )
        self.game.audio_manager.play_music("minigame_theme")
        
    def _get_questions_count(self, game_type: str) -> int:
        """Get number of questions for game type."""
        return 5
        
    def update_minigame(self) -> None:
        """Update mini-game state."""
        if not self.minigame_state:
            return
            
        state = self.minigame_state
        
        # Timer
        if state.time_remaining > 0:
            state.time_remaining -= 1 / 30  # Assuming 30 FPS
            
        # Input handling based on game type
        if state.game_type == "quiz":
            self._update_quiz_input(state)
        elif state.game_type == "code_assemble":
            self._update_assemble_input(state)
        elif state.game_type == "find_error":
            self._update_find_error_input(state)
            
        # Check completion
        if state.current_question >= state.total_questions:
            state.is_complete = True
            self._complete_minigame()
            
    def _update_quiz_input(self, state: MiniGameState) -> None:
        """Handle quiz input."""
        if pyxel.btnp(pyxel.KEY_DOWN):
            state.selected_answer = (state.selected_answer + 1) % 4
            self.game.audio_manager.play_sound("menu_select")
        elif pyxel.btnp(pyxel.KEY_UP):
            state.selected_answer = (state.selected_answer - 1) % 4
            self.game.audio_manager.play_sound("menu_select")
        elif pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_ENTER):
            self._check_quiz_answer(state)
            
    def _check_quiz_answer(self, state: MiniGameState) -> None:
        """Check quiz answer."""
        # Simplified - in full version would check against correct answer
        is_correct = pyxel.rndf() > 0.3  # 70% chance for demo
        
        if is_correct:
            state.score += 10
            state.feedback = "Верно!"
            self.game.audio_manager.play_sound("success")
        else:
            state.feedback = "Ошибка!"
            self.game.audio_manager.play_sound("error")
            
        state.current_question += 1
        
    def _update_assemble_input(self, state: MiniGameState) -> None:
        """Handle code assembly input."""
        pass  # Implementation for code assembly game
        
    def _update_find_error_input(self, state: MiniGameState) -> None:
        """Handle find error input."""
        pass  # Implementation for find error game
        
    def _complete_minigame(self) -> None:
        """Handle minigame completion."""
        self.game.audio_manager.play_sound("lesson_complete")
        
        # Calculate grade based on score
        percentage = self.minigame_state.score / (self.minigame_state.total_questions * 10)
        grade = 5 if percentage >= 0.9 else 4 if percentage >= 0.7 else 3 if percentage >= 0.5 else 2
        
        # Award XP
        lesson = self.lessons.get(self.current_lesson)
        if lesson:
            xp_gain = int(lesson.xp_reward * percentage)
            self.game.player.gain_experience(xp_gain)
            self.game.player.receive_grade("Python", grade)
            
        # Mark lesson as completed
        if self.current_lesson and self.current_lesson not in self.completed_lessons:
            self.completed_lessons.append(self.current_lesson)
            self.lesson_progress[self.current_lesson] = 100.0
            
    def draw_minigame(self) -> None:
        """Draw the mini-game screen."""
        if not self.minigame_state:
            return
            
        state = self.minigame_state
        
        # Background
        pyxel.cls(2)
        
        # Header
        pyxel.rect(0, 0, 256, 16, 0)
        pyxel.text(8, 4, f"Мини-игра: {state.game_type}", 14)
        pyxel.text(180, 4, f"Время: {int(state.time_remaining)}", 10)
        
        # Score and progress
        pyxel.text(8, 200, f"Счёт: {state.score}", 14)
        pyxel.text(100, 200, f"Вопрос: {state.current_question + 1}/{state.total_questions}", 14)
        
        # Game-specific drawing
        if state.game_type == "quiz":
            self._draw_quiz(state)
        elif state.game_type == "code_assemble":
            self._draw_assemble(state)
        elif state.game_type == "find_error":
            self._draw_find_error(state)
            
        # Feedback
        if state.feedback:
            pyxel.rect(80, 100, 96, 20, 0 if "Верно" in state.feedback else 8)
            pyxel.text(88, 106, state.feedback, 14)
            
        # Completion screen
        if state.is_complete:
            self._draw_completion_screen()
            
    def _draw_quiz(self, state: MiniGameState) -> None:
        """Draw quiz game."""
        # Question box
        pyxel.rect(16, 40, 224, 40, 0)
        pyxel.rectb(16, 40, 224, 40, 14)
        pyxel.text(24, 48, "Что выведет print(2 + 2)?", 14)
        
        # Answer options
        answers = ["3", "4", "22", "Error"]
        for i, answer in enumerate(answers):
            color = 10 if i == state.selected_answer else 14
            pyxel.rect(24, 90 + i * 20, 200, 16, 0)
            pyxel.rectb(24, 90 + i * 20, 200, 16, color)
            pyxel.text(32, 94 + i * 20, answer, color)
            
    def _draw_assemble(self, state: MiniGameState) -> None:
        """Draw code assembly game."""
        pyxel.text(24, 48, "Собери код из блоков", 14)
        # Code blocks would be drawn here
        
    def _draw_find_error(self, state: MiniGameState) -> None:
        """Draw find error game."""
        pyxel.text(24, 48, "Найди ошибку в коде", 14)
        # Code with error would be drawn here
        
    def _draw_completion_screen(self) -> None:
        """Draw completion screen."""
        pyxel.rect(48, 80, 160, 80, 0)
        pyxel.rectb(48, 80, 160, 80, 14)
        
        pyxel.text(72, 90, "УРОК ЗАВЕРШЁН!", 10)
        pyxel.text(64, 110, f"Счёт: {self.minigame_state.score}", 14)
        pyxel.text(56, 130, "Нажми ENTER", 14)
        
        if pyxel.btnp(pyxel.KEY_ENTER):
            self.game.return_to_school()
            
    def save_to_dict(self) -> Dict[str, Any]:
        """Save lesson progress to dictionary."""
        return {
            "completed_lessons": self.completed_lessons,
            "lesson_progress": self.lesson_progress,
            "current_lesson": self.current_lesson
        }
        
    def load_from_dict(self, data: Dict[str, Any]) -> None:
        """Load lesson progress from dictionary."""
        self.completed_lessons = data.get("completed_lessons", [])
        self.lesson_progress = data.get("lesson_progress", {})
        self.current_lesson = data.get("current_lesson")
