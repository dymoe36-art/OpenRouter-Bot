FROM python:3.12-slim

WORKDIR /app

# Минимизация слоёв и кэша
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc curl && \
    rm -rf /var/lib/apt/lists/*

# Копируем зависимости и устанавливаем
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем код бота
COPY main.py .

# Создаём .env из переменных окружения (не из файла)
RUN touch .env

# Запуск бота с keep-alive для Railway
CMD ["sh", "-c", "python -u main.py & while true; do curl -s https://httpbin.org/get > /dev/null 2>&1 || true; sleep 300; done"]
