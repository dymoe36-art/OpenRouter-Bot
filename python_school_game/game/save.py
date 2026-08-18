"""
Save manager for handling game save/load functionality.
"""

import json
from typing import Dict, Any, Optional, List
from pathlib import Path
from datetime import datetime


class SaveManager:
    """Manages game save and load operations."""
    
    def __init__(self, save_dir: str = "data/saves"):
        """Initialize the save manager."""
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)
        self.max_slots = 3
        
    def get_save_path(self, slot: int = 0) -> Path:
        """Get the file path for a save slot."""
        return self.save_dir / f"save_{slot}.json"
        
    def save(self, data: Dict[str, Any], slot: int = 0) -> bool:
        """
        Save game data to a slot.
        
        Args:
            data: Dictionary containing all game state data
            slot: Save slot number (0-2)
            
        Returns:
            True if save was successful, False otherwise
        """
        if slot < 0 or slot >= self.max_slots:
            return False
            
        try:
            # Add metadata
            save_data = {
                "metadata": {
                    "timestamp": datetime.now().isoformat(),
                    "version": "1.0.0",
                    "slot": slot
                },
                "game_data": data
            }
            
            # Write to file
            save_path = self.get_save_path(slot)
            with open(save_path, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)
                
            return True
            
        except Exception as e:
            print(f"Error saving game: {e}")
            return False
            
    def load(self, slot: int = 0) -> Optional[Dict[str, Any]]:
        """
        Load game data from a slot.
        
        Args:
            slot: Save slot number (0-2)
            
        Returns:
            Dictionary with game data, or None if load failed
        """
        if slot < 0 or slot >= self.max_slots:
            return None
            
        save_path = self.get_save_path(slot)
        
        if not save_path.exists():
            return None
            
        try:
            with open(save_path, 'r', encoding='utf-8') as f:
                save_data = json.load(f)
                
            # Verify save data structure
            if "game_data" not in save_data:
                return None
                
            return save_data["game_data"]
            
        except Exception as e:
            print(f"Error loading game: {e}")
            return None
            
    def delete(self, slot: int = 0) -> bool:
        """
        Delete a save file.
        
        Args:
            slot: Save slot number (0-2)
            
        Returns:
            True if deletion was successful, False otherwise
        """
        if slot < 0 or slot >= self.max_slots:
            return False
            
        save_path = self.get_save_path(slot)
        
        if save_path.exists():
            try:
                save_path.unlink()
                return True
            except Exception as e:
                print(f"Error deleting save: {e}")
                return False
                
        return False
        
    def exists(self, slot: int = 0) -> bool:
        """Check if a save file exists for a slot."""
        if slot < 0 or slot >= self.max_slots:
            return False
        return self.get_save_path(slot).exists()
        
    def get_metadata(self, slot: int = 0) -> Optional[Dict[str, Any]]:
        """
        Get metadata for a save file without loading full data.
        
        Args:
            slot: Save slot number (0-2)
            
        Returns:
            Dictionary with metadata, or None if no save exists
        """
        if slot < 0 or slot >= self.max_slots:
            return None
            
        save_path = self.get_save_path(slot)
        
        if not save_path.exists():
            return None
            
        try:
            with open(save_path, 'r', encoding='utf-8') as f:
                save_data = json.load(f)
                
            return save_data.get("metadata", {})
            
        except Exception:
            return None
            
    def list_saves(self) -> List[Dict[str, Any]]:
        """
        List all available saves with their metadata.
        
        Returns:
            List of dictionaries containing save information
        """
        saves = []
        
        for slot in range(self.max_slots):
            metadata = self.get_metadata(slot)
            if metadata:
                saves.append({
                    "slot": slot,
                    "timestamp": metadata.get("timestamp", "Unknown"),
                    "version": metadata.get("version", "Unknown"),
                    "exists": True
                })
            else:
                saves.append({
                    "slot": slot,
                    "timestamp": None,
                    "version": None,
                    "exists": False
                })
                
        return saves
        
    def get_all_game_data(self) -> Dict[int, Dict[str, Any]]:
        """
        Get all game data from all slots.
        
        Returns:
            Dictionary mapping slot numbers to game data
        """
        all_data = {}
        
        for slot in range(self.max_slots):
            data = self.load(slot)
            if data:
                all_data[slot] = data
                
        return all_data
        
    def clear_all(self) -> None:
        """Delete all save files."""
        for slot in range(self.max_slots):
            self.delete(slot)
            
    def backup(self, slot: int = 0) -> bool:
        """
        Create a backup of a save file.
        
        Args:
            slot: Save slot number (0-2)
            
        Returns:
            True if backup was successful, False otherwise
        """
        if not self.exists(slot):
            return False
            
        try:
            source_path = self.get_save_path(slot)
            backup_path = self.save_dir / f"save_{slot}_backup.json"
            
            with open(source_path, 'r', encoding='utf-8') as f:
                data = f.read()
                
            with open(backup_path, 'w', encoding='utf-8') as f:
                f.write(data)
                
            return True
            
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False
            
    def restore_backup(self, slot: int = 0) -> bool:
        """
        Restore a save from backup.
        
        Args:
            slot: Save slot number (0-2)
            
        Returns:
            True if restore was successful, False otherwise
        """
        backup_path = self.save_dir / f"save_{slot}_backup.json"
        
        if not backup_path.exists():
            return False
            
        try:
            source_path = self.get_save_path(slot)
            
            with open(backup_path, 'r', encoding='utf-8') as f:
                data = f.read()
                
            with open(source_path, 'w', encoding='utf-8') as f:
                f.write(data)
                
            return True
            
        except Exception as e:
            print(f"Error restoring backup: {e}")
            return False
