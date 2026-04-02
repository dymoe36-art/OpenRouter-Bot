@echo off
echo ========================================
echo   Telegram Bot - Запуск
echo ========================================
echo.

REM Проверка Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ОШИБКА: Python не установлен!
    echo Скачайте с https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Переход в папку бота
cd /d "%~dp0telegram_bot"

REM Проверка .env
if not exist .env (
    echo ВНИМАНИЕ: Файл .env не найден!
    echo Создайте его из .env.example:
    echo   copy ..\.env.example .env
    echo.
    pause
)

REM Установка зависимостей
echo Установка зависимостей...
pip install -r requirements.txt

echo.
echo ========================================
echo   Запуск бота...
echo   Нажмите Ctrl+C для остановки
echo ========================================
echo.

REM Запуск бота
python main.py

pause
