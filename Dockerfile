FROM python:3.12-slim

WORKDIR /app

# Минимизация слоёв и кэша
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc && \
    rm -rf /var/lib/apt/lists/*

# Копируем зависимости и устанавливаем
COPY telegram_bot/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем код бота
COPY telegram_bot/main.py .

# Создаём .env из переменных окружения (не из файла)
RUN touch .env

# Запуск бота
CMD ["python", "-u", "main.py"]
