"""
Inventory module for managing player items and equipment.
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
from enum import Enum


class ItemType(Enum):
    """Types of items in the inventory."""
    BOOK = "book"
    NOTEBOOK = "notebook"
    PEN = "pen"
    COMPUTER = "computer"
    KEY = "key"
    QUEST = "quest"
    CONSUMABLE = "consumable"
    EQUIPMENT = "equipment"
    COLLECTIBLE = "collectible"


@dataclass
class Item:
    """Represents an item in the inventory."""
    item_id: str
    name: str
    description: str
    item_type: ItemType = ItemType.COLLECTIBLE
    icon_color: int = 14
    stackable: bool = False
    max_stack: int = 99
    quantity: int = 1
    is_usable: bool = False
    effect: Optional[Dict[str, Any]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            "item_id": self.item_id,
            "name": self.name,
            "description": self.description,
            "item_type": self.item_type.value,
            "icon_color": self.icon_color,
            "stackable": self.stackable,
            "max_stack": self.max_stack,
            "quantity": self.quantity,
            "is_usable": self.is_usable,
            "effect": self.effect
        }
        
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Item":
        """Load from dictionary."""
        item = cls(
            item_id=data["item_id"],
            name=data["name"],
            description=data["description"]
        )
        item.item_type = ItemType(data.get("item_type", "collectible"))
        item.icon_color = data.get("icon_color", 14)
        item.stackable = data.get("stackable", False)
        item.max_stack = data.get("max_stack", 99)
        item.quantity = data.get("quantity", 1)
        item.is_usable = data.get("is_usable", False)
        item.effect = data.get("effect")
        return item


class InventoryManager:
    """Manages the player's inventory."""
    
    def __init__(self, game):
        """Initialize the inventory manager."""
        self.game = game
        self.items: Dict[str, Item] = {}
        self.max_slots = 20
        
        # Define default items
        self._define_items()
        
    def _define_items(self) -> None:
        """Define all possible items in the game."""
        
        # Books
        self._register_item(Item(
            item_id="python_book_1",
            name="Python для начинающих",
            description="Учебник по основам Python",
            item_type=ItemType.BOOK,
            icon_color=11
        ))
        
        self._register_item(Item(
            item_id="math_book",
            name="Учебник математики",
            description="Алгебра за 6 класс",
            item_type=ItemType.BOOK,
            icon_color=4
        ))
        
        self._register_item(Item(
            item_id="russian_book",
            name="Учебник русского языка",
            description="Грамматика и правописание",
            item_type=ItemType.BOOK,
            icon_color=8
        ))
        
        # School supplies
        self._register_item(Item(
            item_id="notebook",
            name="Тетрадь",
            description="Тетрадь для записи кода",
            item_type=ItemType.NOTEBOOK,
            icon_color=12,
            stackable=True,
            max_stack=5
        ))
        
        self._register_item(Item(
            item_id="pen",
            name="Ручка",
            description="Шариковая ручка",
            item_type=ItemType.PEN,
            icon_color=1,
            stackable=True,
            max_stack=10
        ))
        
        self._register_item(Item(
            item_id="pencil",
            name="Карандаш",
            description="Простой карандаш",
            item_type=ItemType.PEN,
            icon_color=5,
            stackable=True,
            max_stack=10
        ))
        
        # Keys
        self._register_item(Item(
            item_id="classroom_key",
            name="Ключ от кабинета",
            description="Открывает кабинет информатики",
            item_type=ItemType.KEY,
            icon_color=10
        ))
        
        self._register_item(Item(
            item_id="library_card",
            name="Библиотечный билет",
            description="Позволяет брать книги в библиотеке",
            item_type=ItemType.KEY,
            icon_color=3
        ))
        
        # Quest items
        self._register_item(Item(
            item_id="homework_assignment",
            name="Домашнее задание",
            description="Задание по Python от учителя",
            item_type=ItemType.QUEST,
            icon_color=14
        ))
        
        self._register_item(Item(
            item_id="lost_flash_drive",
            name="Флешка",
            description="Чья-то потерянная флешка с данными",
            item_type=ItemType.QUEST,
            icon_color=7
        ))
        
        # Consumables
        self._register_item(Item(
            item_id="apple",
            name="Яблоко",
            description="Свежее яблоко из столовой",
            item_type=ItemType.CONSUMABLE,
            icon_color=8,
            is_usable=True,
            effect={"type": "restore_energy", "value": 10}
        ))
        
        self._register_item(Item(
            item_id="sandwich",
            name="Бутерброд",
            description="Бутерброд из столовой",
            item_type=ItemType.CONSUMABLE,
            icon_color=10,
            is_usable=True,
            effect={"type": "restore_energy", "value": 25}
        ))
        
        # Equipment
        self._register_item(Item(
            item_id="basic_computer",
            name="Компьютер",
            description="Школьный компьютер для уроков",
            item_type=ItemType.COMPUTER,
            icon_color=12
        ))
        
        # Collectibles
        self._register_item(Item(
            item_id="diploma",
            name="Сертификат",
            description="Сертификат об окончании курса Python",
            item_type=ItemType.COLLECTIBLE,
            icon_color=10
        ))
        
        self._register_item(Item(
            item_id="badge",
            name="Значок",
            description="Значок отличника",
            item_type=ItemType.COLLECTIBLE,
            icon_color=10
        ))
        
    def _register_item(self, item: Item) -> None:
        """Register an item definition."""
        if item.item_id not in self.items:
            self.items[item.item_id] = item
            
    def add_item(self, item_id: str, quantity: int = 1) -> bool:
        """Add an item to player's inventory."""
        if item_id not in self.items:
            return False
            
        item = self.items[item_id]
        
        # Check if already in player inventory
        player_inv = self.game.player.inventory
        
        if item.stackable:
            # Find existing stack
            for i, inv_item_id in enumerate(player_inv):
                if inv_item_id == item_id:
                    # Can't easily track quantity with simple list
                    # In full version would use dict
                    break
                    
        # Add to inventory
        for _ in range(quantity):
            player_inv.append(item_id)
            
        self.game.ui_manager.show_notification(f"Получено: {item.name}", 14)
        return True
        
    def remove_item(self, item_id: str, quantity: int = 1) -> bool:
        """Remove an item from inventory."""
        player_inv = self.game.player.inventory
        
        removed = 0
        while removed < quantity and item_id in player_inv:
            player_inv.remove(item_id)
            removed += 1
            
        return removed > 0
        
    def has_item(self, item_id: str, quantity: int = 1) -> bool:
        """Check if player has required quantity of item."""
        count = self.game.player.inventory.count(item_id)
        return count >= quantity
        
    def get_item_count(self, item_id: str) -> int:
        """Get quantity of an item in inventory."""
        return self.game.player.inventory.count(item_id)
        
    def use_item(self, item_id: str) -> bool:
        """Use an item from inventory."""
        if not self.has_item(item_id):
            return False
            
        item = self.items.get(item_id)
        if not item or not item.is_usable:
            return False
            
        # Apply effect
        if item.effect:
            effect_type = item.effect.get("type")
            effect_value = item.effect.get("value", 0)
            
            if effect_type == "restore_energy":
                # Would affect player energy in full version
                pass
                
        # Remove consumable
        if item.item_type == ItemType.CONSUMABLE:
            self.remove_item(item_id)
            
        self.game.audio_manager.play_sound("success")
        return True
        
    def get_inventory_list(self) -> List[Item]:
        """Get list of items in player inventory."""
        result = []
        seen = set()
        
        for item_id in self.game.player.inventory:
            if item_id in self.items and item_id not in seen:
                item = self.items[item_id].__dict__.copy()
                item["quantity"] = self.get_item_count(item_id)
                result.append(item)
                seen.add(item_id)
                
        return result
        
    def sort_inventory(self) -> None:
        """Sort inventory by item type."""
        type_order = {
            ItemType.QUEST: 0,
            ItemType.KEY: 1,
            ItemType.CONSUMABLE: 2,
            ItemType.BOOK: 3,
            ItemType.EQUIPMENT: 4,
            ItemType.COLLECTIBLE: 5
        }
        
        self.game.player.inventory.sort(
            key=lambda x: type_order.get(self.items.get(x, Item("", "", "")).item_type, 99)
        )
        
    def clear_inventory(self) -> None:
        """Clear all items from inventory."""
        self.game.player.inventory.clear()
        
    def to_dict(self) -> Dict[str, Any]:
        """Save inventory state."""
        return {
            "player_items": self.game.player.inventory,
            "item_definitions": {k: v.to_dict() for k, v in self.items.items()}
        }
        
    def load_from_dict(self, data: Dict[str, Any]) -> None:
        """Load inventory state."""
        self.game.player.inventory = data.get("player_items", [])
        
        # Reload item definitions
        items_data = data.get("item_definitions", {})
        for item_id, item_data in items_data.items():
            if item_id in self.items:
                self.items[item_id] = Item.from_dict(item_data)
