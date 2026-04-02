# Деплой Telegram бота на бесплатный сервер 24/7

## Рекомендованный вариант: Oracle Cloud Always Free

Бесплатный VPS с 4 ARM ядрами, 24 ГБ RAM — работает **навсегда**, не спинится.

---

## Шаг 1: Регистрация в Oracle Cloud

1. Перейди на https://www.oracle.com/cloud/free/
2. Нажми "Start for Free"
3. Заполни форму (нужна карта для верификации, списывают $1 и возвращают)
4. После регистрации зайди в консоль: https://cloud.oracle.com/

## Шаг 2: Создание VM

1. В консоли: **Compute → Instances → Create Instance**
2. Выбери:
   - **Image:** Canonical Ubuntu 22.04 или 24.04
   - **Shape:** VM.Standard.A1.Flex (Ampere ARM) — 4 OCPU, 24 GB RAM
   - **Boot volume:** 50 GB (минимум)
3. **Networking:** создай VCN и subnet (автоматически)
4. **SSH ключ:** скачай приватный ключ или загрузи свой публичный
5. Нажми **Create**

## Шаг 3: Настройка файрвола

### В Oracle Cloud Console:
1. Зайди в **Virtual Cloud Networks → <твой VCN> → Security Lists**
2. Добавь **Ingress Rule**:
   - Source: `0.0.0.0/0`
   - IP Protocol: `TCP`
   - Destination Port Range: `22` (SSH)
   - (остальные порты не нужны — бот работает через polling)

### На сервере (по SSH):
```bash
ssh -i <путь_к_ключу> ubuntu@<public_ip>

# Отключить ufw (он блокирует всё по умолчанию)
sudo ufw disable

# Или открыть SSH
sudo ufw allow 22/tcp
sudo ufw enable
```

## Шаг 4: Установка Docker

```bash
# Подключись по SSH
ssh -i <путь_к_ключу> ubuntu@<public_ip>

# Установи Docker
curl -fsSL https://get.docker.com | sh

# Добавь пользователя в группу docker
sudo usermod -aG docker $USER

# Выйди и зайди снова
exit
ssh -i <путь_к_ключу> ubuntu@<public_ip>

# Проверь
docker --version
docker compose version
```

## Шаг 5: Загрузка проекта

### Вариант A: Через Git (рекомендуется)
```bash
# Залей код на GitHub (если ещё не сделал)
# Затем на сервере:
git clone https://github.com/<твой_username>/OpenRouter-Bot.git
cd OpenRouter-Bot
```

### Вариант B: Через SCP
```bash
# С локальной машины:
scp -i <путь_к_ключу> -r C:\OpenRouter-Bot ubuntu@<public_ip>:/home/ubuntu/OpenRouter-Bot
```

### Вариант C: Через SFTP (FileZilla, WinSCP)
Подключись к серверу и скопируй папку `OpenRouter-Bot`.

## Шаг 6: Настройка .env

```bash
cd ~/OpenRouter-Bot

# Создай .env из шаблона
cp .env.example .env

# Отредактируй (вставь свои ключи)
nano .env
```

Содержимое `.env`:
```
TELEGRAM_TOKEN=123456:ABC-DEF...
OPENROUTER_API_KEY=sk-or-v1-...
HUGGINGFACE_API_KEY=hf_...  # опционально
```

### Где взять ключи:
- **TELEGRAM_TOKEN:** @BotFather в Telegram → `/newbot`
- **OPENROUTER_API_KEY:** https://openrouter.ai/keys → Create Key
- **HUGGINGFACE_API_KEY:** https://huggingface.co/settings/tokens → New Token

## Шаг 7: Запуск бота

```bash
cd ~/OpenRouter-Bot

# Сделать скрипт исполняемым
chmod +x deploy/deploy.sh

# Запустить
bash deploy/deploy.sh
```

Или вручную:
```bash
docker compose up -d --build
```

## Шаг 8: Автозапуск при перезагрузке

```bash
# Скопировать systemd сервис
sudo cp deploy/telegram-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot.service
sudo systemctl start telegram-bot.service

# Проверить статус
sudo systemctl status telegram-bot.service
```

## Шаг 9: Проверка

```bash
# Логи бота
docker compose logs -f

# Статус контейнера
docker compose ps

# Перезапуск
docker compose restart
```

---

## Альтернативные бесплатные серверы

### Railway (проще, но с лимитами)
- $5 кредит/мес, хватает на бота
- Деплой через GitHub
- Не требует настройки сервера
- URL: https://railway.app/

### Render (бесплатный tier)
- Бесплатный web-сервис
- Засыпает через 15 мин бездействия (для polling бота это НЕ проблема!)
- URL: https://render.com/

### Fly.io
- 3 shared CPU, 256 MB RAM бесплатно
- URL: https://fly.io/

---

## Команды управления

```bash
# Посмотреть логи
docker compose logs -f

# Остановить
docker compose down

# Перезапустить
docker compose restart

# Обновить код и пересобрать
git pull
docker compose up -d --build

# Очистить старые образы
docker system prune -f
```

## Мониторинг (опционально)

```bash
# Установить htop
sudo apt install htop -y
htop

# Проверить использование диска
df -h

# Проверить использование RAM
free -h
```

---

## Troubleshooting

### Бот не запускается
```bash
docker compose logs --tail=50
```

### Ошибка "TELEGRAM_TOKEN not found"
Проверь файл `.env` — он должен быть в той же папке, что и `docker-compose.yml`.

### Docker не запускается после перезагрузки
```bash
sudo systemctl enable docker
sudo systemctl start docker
```

### Обновить образы Python
```bash
docker compose pull
docker compose up -d --build
```
