import os
import asyncio
import aiohttp
import logging
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Optional

from aiogram import Bot, Dispatcher, Router, types, F
from aiogram.filters import Command, StateFilter
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
HF_TOKEN = os.getenv("HF_TOKEN")
HF_MODEL = "mistralai/Mistral-7B-Instruct-v0.2"
HF_API_URL = f"https://api-inference.huggingface.co/models/{HF_MODEL}"

user_contexts = defaultdict(list)
user_cooldowns = defaultdict(datetime)
typing_messages = {}


class ChatState(StatesGroup):
    waiting_for_message = State()


def get_main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="💬 Chat")],
            [KeyboardButton(text="🧠 Reset Context"), KeyboardButton(text="ℹ️ Help")],
        ],
        resize_keyboard=True,
        one_time_keyboard=False,
    )


def split_text(text: str, max_length: int = 4000) -> list[str]:
    if len(text) <= max_length:
        return [text]

    messages = []
    current_message = ""

    sentences = text.replace("。", "。\n").replace("!", "!\n").replace("?", "?\n").split("\n")

    for sentence in sentences:
        if len(current_message) + len(sentence) + 1 <= max_length:
            current_message += sentence + "\n"
        else:
            if current_message:
                messages.append(current_message.strip())
            current_message = sentence + "\n"

    if current_message.strip():
        messages.append(current_message.strip())

    return messages if messages else [text[:max_length]]


async def query_hf(prompt: str) -> Optional[str]:
    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json",
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 300,
            "temperature": 0.7,
        },
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(HF_API_URL, json=payload, headers=headers, timeout=aiohttp.ClientTimeout(total=30)) as resp:
                if resp.status == 200:
                    result = await resp.json()
                    if isinstance(result, list) and len(result) > 0:
                        generated = result[0].get("generated_text", "")
                    else:
                        generated = result.get("generated_text", "")

                    cleaned = generated.replace(prompt, "").strip()
                    return cleaned if cleaned else None
                elif resp.status == 503:
                    return None
                else:
                    logger.error(f"HF API error: {resp.status}")
                    return None
    except asyncio.TimeoutError:
        logger.error("HF API timeout")
        return None
    except Exception as e:
        logger.error(f"HF API exception: {e}")
        return None


def add_context(user_id: int, role: str, text: str) -> None:
    user_contexts[user_id].append({"role": role, "text": text})
    if len(user_contexts[user_id]) > 5:
        user_contexts[user_id] = user_contexts[user_id][-5:]


def build_prompt(user_id: int, user_message: str) -> str:
    system_prompt = "You are a helpful AI assistant."
    history = "\n".join([f"{msg['role']}: {msg['text']}" for msg in user_contexts[user_id][-4:]])

    if history:
        return f"{system_prompt}\n{history}\nUser: {user_message}\nAI:"
    else:
        return f"{system_prompt}\nUser: {user_message}\nAI:"


def check_cooldown(user_id: int) -> bool:
    now = datetime.now()
    last_time = user_cooldowns.get(user_id)

    if last_time is None:
        user_cooldowns[user_id] = now
        return True

    if now - last_time < timedelta(seconds=1.5):
        return False

    user_cooldowns[user_id] = now
    return True


router = Router()


@router.message(Command("start"))
async def start_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(ChatState.waiting_for_message)
    await message.answer(
        "👋 Welcome to AI Chat Bot!\n\nI'm powered by Mistral AI. Select an option below to get started.",
        reply_markup=get_main_keyboard(),
    )


@router.message(Command("help"))
async def help_handler(message: Message) -> None:
    help_text = (
        "ℹ️ **How to use this bot:**\n\n"
        "1. Press **💬 Chat** to start chatting with AI\n"
        "2. Type your message - I'll respond!\n"
        "3. Press **🧠 Reset Context** to clear conversation history\n"
        "4. Press **ℹ️ Help** to see this message\n\n"
        "⚡ Tips:\n"
        "- Max input: 2000 characters\n"
        "- I remember last 5 messages for context\n"
        "- Long responses split automatically"
    )
    await message.answer(help_text, reply_markup=get_main_keyboard())


@router.message(F.text == "ℹ️ Help")
async def help_button_handler(message: Message) -> None:
    help_text = (
        "ℹ️ **How to use this bot:**\n\n"
        "1. Press **💬 Chat** to start chatting with AI\n"
        "2. Type your message - I'll respond!\n"
        "3. Press **🧠 Reset Context** to clear conversation history\n"
        "4. Press **ℹ️ Help** to see this message\n\n"
        "⚡ Tips:\n"
        "- Max input: 2000 characters\n"
        "- I remember last 5 messages for context\n"
        "- Long responses split automatically"
    )
    await message.answer(help_text, reply_markup=get_main_keyboard())


@router.message(F.text == "💬 Chat")
async def chat_mode_handler(message: Message, state: FSMContext) -> None:
    await state.set_state(ChatState.waiting_for_message)
    await message.answer("💬 Chat mode activated! Type your message:", reply_markup=get_main_keyboard())


@router.message(F.text == "🧠 Reset Context")
async def reset_context_handler(message: Message) -> None:
    user_contexts[message.from_user.id] = []
    await message.answer("✅ Context cleared! Ready for a fresh conversation.", reply_markup=get_main_keyboard())


@router.message(ChatState.waiting_for_message)
async def message_handler(message: Message, state: FSMContext) -> None:
    user_id = message.from_user.id
    user_text = message.text

    if not user_text or user_text.strip() == "":
        return

    if len(user_text) > 2000:
        await message.answer("⚠️ Message too long (max 2000 chars)", reply_markup=get_main_keyboard())
        return

    if not check_cooldown(user_id):
        await message.answer("⏱️ Please wait a moment before sending another message", reply_markup=get_main_keyboard())
        return

    typing_msg = await message.answer("⏳ Thinking...", reply_markup=get_main_keyboard())
    typing_messages[user_id] = typing_msg.message_id

    try:
        add_context(user_id, "User", user_text)
        prompt = build_prompt(user_id, user_text)
        response = await query_hf(prompt)

        if typing_user_msg := typing_messages.get(user_id):
            try:
                await message.bot.delete_message(user_id, typing_user_msg)
            except:
                pass
            typing_messages.pop(user_id, None)

        if response is None:
            await message.answer("⚠️ AI is temporarily unavailable. Please try again later.", reply_markup=get_main_keyboard())
            return

        add_context(user_id, "AI", response)
        response_chunks = split_text(response)

        for chunk in response_chunks:
            await message.answer(chunk, reply_markup=get_main_keyboard())

    except Exception as e:
        logger.error(f"Error in message handler: {e}")
        if typing_user_msg := typing_messages.get(user_id):
            try:
                await message.bot.delete_message(user_id, typing_user_msg)
            except:
                pass
            typing_messages.pop(user_id, None)
        await message.answer("⚠️ An error occurred. Please try again.", reply_markup=get_main_keyboard())


async def main() -> None:
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()
    dp.include_router(router)

    print("Bot started ✅")
    print(f"Bot running with HF model: {HF_MODEL}")

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())