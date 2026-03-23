from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.enums import ChatAction
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

import asyncio

router = Router()

# Словарь для хранения анкет пользователей (в памяти)
user_profiles = {}

# Класс состояний для регистрации
class Reg(StatesGroup):
    name = State()
    age = State()
    city = State()

@router.message(CommandStart())
async def start(message: Message):
    await message.bot.send_chat_action(chat_id=message.from_user.id, action=ChatAction.TYPING)
    await asyncio.sleep(0.5)
    await message.reply(f"Здравствуйте, {message.from_user.first_name}!\nИспользуйте /reg для заполнения анкеты.\n/profile для просмотра анкеты.")

@router.message(Command("reg"))
async def cmd_reg(message: Message, state: FSMContext):
    await state.set_state(Reg.name)
    await message.answer("Введите ваше имя:")

@router.message(Reg.name)
async def process_name(message: Message, state: FSMContext):
    if not message.text:
        await message.answer("Пожалуйста, отправьте имя текстом. Начните заново /reg")
        return
    await state.update_data(name=message.text.strip())
    await state.set_state(Reg.age)
    await message.answer("Введите ваш возраст (число):")

@router.message(Reg.age)
async def process_age(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Возраст должен быть числом. Попробуйте ещё раз:")
        return
    age = int(message.text)
    if age < 1 or age > 120:
        await message.answer("Введите реальный возраст (от 1 до 120):")
        return
    await state.update_data(age=age)
    await state.set_state(Reg.city)
    await message.answer("Введите ваш город:")

@router.message(Reg.city)
async def process_city(message: Message, state: FSMContext):
    if not message.text:
        await message.answer("Пожалуйста, введите название города.")
        return
    city = message.text.strip()
    await state.update_data(city=city)
    data = await state.get_data()

    # Сохраняем анкету в словарь
    user_id = message.from_user.id
    user_profiles[user_id] = {
        "name": data["name"],
        "age": data["age"],
        "city": data["city"]
    }

    # Выводим итоговую анкету
    await message.answer(
        f"✅ Регистрация завершена!\n\n"
        f"Имя: {data['name']}\n"
        f"Возраст: {data['age']}\n"
        f"Город: {data['city']}"
    )

    # Очищаем состояние
    await state.clear()

@router.message(Command("profile"))
async def show_profile(message: Message):
    user_id = message.from_user.id
    profile = user_profiles.get(user_id)
    if not profile:
        await message.answer("Вы ещё не заполнили анкету. Используйте /reg")
        return
    await message.answer(
        f"📋 Ваша анкета:\n\n"
        f"Имя: {profile['name']}\n"
        f"Возраст: {profile['age']}\n"
        f"Город: {profile['city']}"
    )