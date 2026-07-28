# 🤖 AI Telegram Chat Bot

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-5.9+-blue?logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Node.js-24-green?logo=node.js&logoColor=white" alt="Node.js">
  <img src="https://img.shields.io/badge/Docker-Ready-blue?logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License">
</p>

<p align="center">
  <strong>A powerful AI-powered Telegram bot with context-aware conversations, built with Mistral AI and aiogram</strong>
</p>

---

## 📖 Table of Contents

- [✨ Features](#-features)
- [🏗️ Architecture](#️-architecture)
- [🚀 Quick Start](#-quick-start)
- [📦 Deployment](#-deployment)
- [⚙️ Configuration](#️-configuration)
- [🛠️ Development](#️-development)
- [📚 API Reference](#-api-reference)
- [🤝 Contributing](#-contributing)
- [📄 License](#-license)

---

## ✨ Features

<table>
  <tr>
    <td>
      <h3>🧠 AI-Powered</h3>
      <p>Powered by Mistral-7B-Instruct-v0.2 via Hugging Face API</p>
    </td>
    <td>
      <h3>💬 Context-Aware</h3>
      <p>Remembers last 5 messages for natural conversations</p>
    </td>
    <td>
      <h3>⚡ Fast Response</h3>
      <p>Async architecture with cooldown protection</p>
    </td>
  </tr>
  <tr>
    <td>
      <h3>🔒 Secure</h3>
      <p>Environment-based configuration, no hardcoded secrets</p>
    </td>
    <td>
      <h3>📱 User-Friendly</h3>
      <p>Interactive keyboard buttons and helpful commands</p>
    </td>
    <td>
      <h3>🐳 Docker Ready</h3>
      <p>One-command deployment with Docker Compose</p>
    </td>
  </tr>
</table>

### Key Capabilities

- ✅ **Smart Text Splitting** - Automatically splits long responses (max 4000 chars per message)
- ✅ **Conversation History** - Maintains context across multiple messages
- ✅ **Rate Limiting** - Built-in cooldown (1.5s) to prevent abuse
- ✅ **Error Handling** - Graceful fallbacks when AI is unavailable
- ✅ **Typing Indicators** - Shows "Thinking..." status while processing
- ✅ **Context Reset** - Clear conversation history anytime

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Workspace Monorepo                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌──────────────────┐          ┌────────────────────────────┐   │
│  │  telegram_bot/   │          │   artifacts/api-server/    │   │
│  │                  │          │                            │   │
│  │  🐍 Python Bot   │          │   🟨 Express API Server    │   │
│  │  • main.py       │          │   • REST endpoints         │   │
│  │  • aiogram       │          │   • PostgreSQL + Drizzle   │   │
│  │  • Mistral AI    │          │   • Zod validation         │   │
│  └──────────────────┘          └────────────────────────────┘   │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                    lib/ (Shared Libraries)                │   │
│  │  ┌─────────────┐ ┌──────────────┐ ┌───────────────────┐  │   │
│  │  │ api-spec/   │ │ api-zod/     │ │ db/               │  │   │
│  │  │ OpenAPI     │ │ Zod schemas  │ │ Drizzle ORM       │  │   │
│  │  └─────────────┘ └──────────────┘ └───────────────────┘  │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘

                      ┌─────────────────────┐
                      │   Telegram Users    │
                      └──────────┬──────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Bot Flow Diagram                           │
│                                                                  │
│  /start → Welcome Message → 💬 Chat Button                      │
│                               │                                  │
│                               ▼                                  │
│  User Message → Validation → Cooldown Check → AI Processing     │
│                               │                                  │
│                               ▼                                  │
│  Response ← Text Split ← Hugging Face API ← Context Building    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Tech Stack

| Component | Technology |
|-----------|------------|
| **Bot Framework** | aiogram 3.x |
| **AI Model** | Mistral-7B-Instruct-v0.2 |
| **API Provider** | Hugging Face Inference API |
| **Monorepo** | pnpm workspaces |
| **Backend** | Express 5 + TypeScript |
| **Database** | PostgreSQL + Drizzle ORM |
| **Validation** | Zod |
| **Deployment** | Docker + Docker Compose |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 24+
- pnpm
- Docker & Docker Compose (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ai-telegram-bot.git
cd ai-telegram-bot
```

### 2. Install Dependencies

```bash
# Install Python dependencies
pip install -r telegram_bot/requirements.txt

# Install Node.js dependencies
pnpm install
```

### 3. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your credentials:

```env
TELEGRAM_TOKEN=your_telegram_bot_token_here
OPENROUTER_API_KEY=your_openrouter_api_key_here
HUGGINGFACE_API_KEY=your_huggingface_api_key_here
```

### 4. Run the Bot

#### Option A: Direct Execution

```bash
python main.py
```

#### Option B: Using Docker

```bash
docker compose up -d --build
```

#### Option C: Development Mode

```bash
# Windows
run-bot.bat

# Linux/Mac
python -u main.py
```

---

## 📦 Deployment

### 🏆 Recommended: Oracle Cloud Always Free

Get **4 ARM cores + 24GB RAM** forever free!

<details>
<summary><strong>Step-by-step Guide</strong></summary>

1. **Register** at [Oracle Cloud Free Tier](https://www.oracle.com/cloud/free/)
2. **Create VM**: Compute → Instances → VM.Standard.A1.Flex
3. **Setup Firewall**: Open port 22 for SSH
4. **Install Docker**:
   ```bash
   curl -fsSL https://get.docker.com | sh
   sudo usermod -aG docker $USER
   ```
5. **Deploy**:
   ```bash
   git clone <your-repo>
   cd ai-telegram-bot
   docker compose up -d --build
   ```

</details>

### Alternative Platforms

| Platform | Free Tier | Notes |
|----------|-----------|-------|
| **Railway** | $5 credit/month | Easy GitHub deploy |
| **Render** | Free tier | Sleeps after 15min |
| **Fly.io** | 3 shared CPU, 256MB | Good for small bots |

See [`DEPLOY.md`](./DEPLOY.md) for detailed deployment instructions.

---

## ⚙️ Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `TELEGRAM_TOKEN` | ✅ | Bot token from @BotFather |
| `HF_TOKEN` | ✅ | Hugging Face API token |
| `OPENROUTER_API_KEY` | ❌ | Optional alternative API |

### Getting API Keys

#### Telegram Bot Token
1. Open [@BotFather](https://t.me/BotFather) in Telegram
2. Send `/newbot` command
3. Follow instructions to create your bot
4. Copy the token

#### Hugging Face Token
1. Go to [Hugging Face Tokens](https://huggingface.co/settings/tokens)
2. Click "New Token"
3. Select "Read" permissions
4. Copy the token (starts with `hf_`)

---

## 🛠️ Development

### Project Structure

```
ai-telegram-bot/
├── main.py                 # Bot entry point
├── requirements.txt        # Python dependencies
├── package.json           # Node.js workspace config
├── docker-compose.yml     # Docker orchestration
├── Dockerfile             # Container build instructions
├── .env.example           # Environment template
├── DEPLOY.md              # Deployment guide
├── artifacts/
│   └── api-server/        # Express API application
├── lib/
│   ├── api-spec/          # OpenAPI specifications
│   ├── api-zod/           # Generated Zod schemas
│   ├── api-client-react/  # React Query hooks
│   └── db/                # Database layer
└── scripts/               # Utility scripts
```

### Available Commands

```bash
# Type checking
pnpm run typecheck

# Build all packages
pnpm run build

# Run dev server
pnpm --filter @workspace/api-server run dev

# Database migrations
pnpm --filter @workspace/db run push

# Code generation from OpenAPI spec
pnpm --filter @workspace/api-spec run codegen
```

### Running Tests

```bash
# TODO: Add test suite
```

---

## 📚 API Reference

### Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Initialize bot and show welcome message |
| `/help` | Display usage instructions |

### Keyboard Buttons

- **💬 Chat** - Activate chat mode
- **🧠 Reset Context** - Clear conversation history
- **ℹ️ Help** - Show help message

### Message Limits

| Limit | Value |
|-------|-------|
| Max input length | 2000 characters |
| Max response chunk | 4000 characters |
| Context history | Last 5 messages |
| Cooldown period | 1.5 seconds |

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Follow existing code style
- Add comments for complex logic
- Update documentation as needed
- Test thoroughly before submitting

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- [aiogram](https://docs.aiogram.dev/) - Modern asyncio Telegram Bot API framework
- [Mistral AI](https://mistral.ai/) - Powerful open-weight language models
- [Hugging Face](https://huggingface.co/) - AI community and inference API
- [Drizzle ORM](https://orm.drizzle.team/) - TypeScript ORM for SQL databases

---

<p align="center">
  <strong>Made with ❤️ by the Community</strong>
</p>

<p align="center">
  <sub>If you find this project helpful, please give it a ⭐ on GitHub!</sub>
</p>
