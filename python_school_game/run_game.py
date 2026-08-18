#!/usr/bin/env python3
"""
Python School RPG - Educational 2D Game
Learn Python programming through an engaging school adventure!

Run this file to start the game.
Controls:
- Arrow Keys / WASD: Move player
- Space / Z: Interact (talk to NPCs, open doors)
- Escape: Pause menu
- I: Inventory
- Q: Quest log
- M: Map
"""

import sys
from pathlib import Path

# Add game directory to path
sys.path.insert(0, str(Path(__file__).parent))

from game.main import main

if __name__ == "__main__":
    print("=" * 50)
    print("PYTHON SCHOOL RPG")
    print("Изучай Python в российской школе!")
    print("=" * 50)
    print()
    print("Управление:")
    print("  Стрелки/WASD - Перемещение")
    print("  Space/Z - Взаимодействие")
    print("  Escape - Пауза")
    print("  I - Инвентарь")
    print("  Q - Задания")
    print("  M - Карта")
    print()
    print("Запуск игры...")
    print()
    
    try:
        main()
    except KeyboardInterrupt:
        print("\nИгра завершена.")
    except Exception as e:
        print(f"\nОшибка: {e}")
        import traceback
        traceback.print_exc()
