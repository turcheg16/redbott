import asyncio
import os
import logging

from dotenv import load_dotenv

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if BOT_TOKEN is None:
    raise ValueError("Не найден BOT_TOKEN. Проверь файл .env")


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


user_scores = {}
quiz_scores = {}


def get_user_info_from_message(message: Message):
    user = message.from_user

    user_id = user.id
    username = user.username
    first_name = user.first_name
    last_name = user.last_name

    return user_id, username, first_name, last_name


def get_user_info_from_callback(callback: CallbackQuery):
    user = callback.from_user

    user_id = user.id
    username = user.username
    first_name = user.first_name
    last_name = user.last_name

    return user_id, username, first_name, last_name


def log_message_action(message: Message, action: str):
    user_id, username, first_name, last_name = get_user_info_from_message(message)

    logger.info(
        f"Пользователь сделал действие: {action} | "
        f"user_id={user_id} | "
        f"username=@{username} | "
        f"name={first_name} {last_name}"
    )


def log_button_action(callback: CallbackQuery, action: str):
    user_id, username, first_name, last_name = get_user_info_from_callback(callback)

    logger.info(
        f"Пользователь нажал кнопку: {action} | "
        f"callback_data={callback.data} | "
        f"user_id={user_id} | "
        f"username=@{username} | "
        f"name={first_name} {last_name}"
    )


def add_score(user_id: int, points: int):
    if user_id not in user_scores:
        user_scores[user_id] = 0

    user_scores[user_id] += points

    logger.info(
        f"Начислены очки | user_id={user_id} | "
        f"points={points} | total={user_scores[user_id]}"
    )


def reset_score(user_id: int):
    user_scores[user_id] = 0

    logger.info(f"Счёт пользователя сброшен | user_id={user_id}")


def get_score(user_id: int):
    return user_scores.get(user_id, 0)


def add_quiz_score(user_id: int, points: int):
    if user_id not in quiz_scores:
        quiz_scores[user_id] = 0

    quiz_scores[user_id] += points

    logger.info(
        f"Начислены очки викторины | user_id={user_id} | "
        f"points={points} | total={quiz_scores[user_id]}"
    )


def reset_quiz_score(user_id: int):
    quiz_scores[user_id] = 0

    logger.info(f"Счёт викторины сброшен | user_id={user_id}")


def get_quiz_score(user_id: int):
    return quiz_scores.get(user_id, 0)


def main_menu_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(text="🎮 Начать", callback_data="start_game")
    kb.button(text="📚 Узнать теорию", callback_data="theory")
    kb.button(text="🧠 Мини-викторина", callback_data="quiz_start")
    kb.button(text="📋 Финальная памятка", callback_data="memo")

    kb.adjust(1)

    return kb.as_markup()


def surprise_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="✅ Привести войска в готовность",
        callback_data="surprise_ready"
    )

    kb.button(
        text="⏳ Ждать приказа",
        callback_data="surprise_wait"
    )

    kb.adjust(1)

    return kb.as_markup()


def command_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="⬅️ Отступить, чтобы не попасть в окружение",
        callback_data="command_retreat"
    )

    kb.button(
        text="🛡 Держать позиции любой ценой",
        callback_data="command_hold"
    )

    kb.adjust(1)

    return kb.as_markup()


def repression_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="🎖 Опытные генералы",
        callback_data="repression_old"
    )

    kb.button(
        text="🧑‍✈️ Новые командиры",
        callback_data="repression_new"
    )

    kb.adjust(1)

    return kb.as_markup()


def army_training_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="🔢 Главное — количество техники",
        callback_data="training_quantity"
    )

    kb.button(
        text="⚙️ Главное — уметь её использовать",
        callback_data="training_skill"
    )

    kb.adjust(1)

    return kb.as_markup()


def germany_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="➡️ Перейти к итогу",
        callback_data="final"
    )

    kb.adjust(1)

    return kb.as_markup()


def final_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="📋 Получить памятку",
        callback_data="memo"
    )

    kb.button(
        text="🧠 Пройти мини-викторину",
        callback_data="quiz_start"
    )

    kb.button(
        text="🔁 Пройти заново",
        callback_data="start_game"
    )

    kb.button(
        text="🏠 Главное меню",
        callback_data="main_menu"
    )

    kb.adjust(1)

    return kb.as_markup()


def theory_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(text="🎮 Начать интерактив", callback_data="start_game")
    kb.button(text="🧠 Проверить себя", callback_data="quiz_start")
    kb.button(text="📋 Финальная памятка", callback_data="memo")
    kb.button(text="🏠 Главное меню", callback_data="main_menu")

    kb.adjust(1)

    return kb.as_markup()


def memo_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(text="🎮 Пройти интерактив", callback_data="start_game")
    kb.button(text="🧠 Мини-викторина", callback_data="quiz_start")
    kb.button(text="🏠 Главное меню", callback_data="main_menu")

    kb.adjust(1)

    return kb.as_markup()


def quiz_q1_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="1️⃣ Хорошая связь между частями",
        callback_data="quiz_1_wrong_1"
    )

    kb.button(
        text="2️⃣ Быстро меняющаяся обстановка и слабая координация",
        callback_data="quiz_1_right"
    )

    kb.button(
        text="3️⃣ Полное превосходство СССР",
        callback_data="quiz_1_wrong_2"
    )

    kb.adjust(1)

    return kb.as_markup()


def quiz_q2_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="1️⃣ Потому что техника была не нужна",
        callback_data="quiz_2_wrong_1"
    )

    kb.button(
        text="2️⃣ Потому что не хватало связи, топлива, ремонта и подготовки",
        callback_data="quiz_2_right"
    )

    kb.button(
        text="3️⃣ Потому что Германия не использовала танки",
        callback_data="quiz_2_wrong_2"
    )

    kb.adjust(1)

    return kb.as_markup()


def quiz_q3_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="1️⃣ Ударили по опыту командного состава",
        callback_data="quiz_3_right"
    )

    kb.button(
        text="2️⃣ Усилили немецкую авиацию",
        callback_data="quiz_3_wrong_1"
    )

    kb.button(
        text="3️⃣ Полностью решили проблему управления",
        callback_data="quiz_3_wrong_2"
    )

    kb.adjust(1)

    return kb.as_markup()


def quiz_q4_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="1️⃣ Медленное наступление без авиации",
        callback_data="quiz_4_wrong_1"
    )

    kb.button(
        text="2️⃣ Быстрые удары танков, авиации и окружения",
        callback_data="quiz_4_right"
    )

    kb.button(
        text="3️⃣ Только оборона городов",
        callback_data="quiz_4_wrong_2"
    )

    kb.adjust(1)

    return kb.as_markup()


def quiz_q5_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(
        text="1️⃣ Одна ошибка Сталина",
        callback_data="quiz_5_wrong_1"
    )

    kb.button(
        text="2️⃣ Только плохая погода",
        callback_data="quiz_5_wrong_2"
    )

    kb.button(
        text="3️⃣ Сочетание нескольких причин",
        callback_data="quiz_5_right"
    )

    kb.adjust(1)

    return kb.as_markup()


def quiz_result_keyboard():
    kb = InlineKeyboardBuilder()

    kb.button(text="🔁 Пройти викторину заново", callback_data="quiz_start")
    kb.button(text="🎮 Пройти интерактив", callback_data="start_game")
    kb.button(text="📋 Финальная памятка", callback_data="memo")
    kb.button(text="🏠 Главное меню", callback_data="main_menu")

    kb.adjust(1)

    return kb.as_markup()


@dp.message(CommandStart())
async def start_command(message: Message):
    log_message_action(message, "написал /start")

    text = (
        "🔥 <b>Интерактивный бот по истории</b>\n\n"
        "Ты — командир Красной армии, июнь 1941 года.\n"
        "Германия готовится к нападению на СССР.\n\n"
        "Твоя задача — принимать решения и понять, почему СССР "
        "терпел серьёзные неудачи в 1941–1942 гг.\n\n"
        "В боте есть:\n"
        "🎮 интерактивный сценарий;\n"
        "⭐ система очков за решения;\n"
        "📚 краткая теория;\n"
        "🧠 мини-викторина;\n"
        "📋 финальная памятка.\n\n"
        "Выбери действие:"
    )

    await message.answer(
        text,
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML"
    )


@dp.callback_query(F.data == "main_menu")
async def main_menu(callback: CallbackQuery):
    log_button_action(callback, "Главное меню")

    text = (
        "🏠 <b>Главное меню</b>\n\n"
        "Выбери, что хочешь сделать:"
    )

    await callback.message.edit_text(
        text,
        reply_markup=main_menu_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "theory")
async def theory(callback: CallbackQuery):
    log_button_action(callback, "Узнать теорию")

    text = (
        "📚 <b>Краткая теория</b>\n\n"
        "Причины неудач СССР в 1941–1942 гг. были комплексными.\n\n"
        "1. <b>Внезапность нападения</b> — несмотря на данные разведки, "
        "войска не были полностью приведены в боевую готовность.\n\n"
        "2. <b>Ошибки управления</b> — в первые месяцы войны связь, координация "
        "и принятие решений часто работали плохо.\n\n"
        "3. <b>Репрессии командного состава</b> — часть опытных военных была "
        "устранена в 1930-е годы, а новые командиры не всегда имели нужный опыт.\n\n"
        "4. <b>Слабая подготовка армии</b> — техника была, но её не всегда "
        "умели эффективно использовать, не хватало связи, топлива, ремонта и "
        "слаженности частей.\n\n"
        "5. <b>Сила Германии</b> — немецкая армия имела опыт войны в Европе, "
        "использовала блицкриг и хорошо координировала авиацию, танки и пехоту.\n\n"
        "Теперь можешь пройти интерактив или проверить себя в мини-викторине."
    )

    await callback.message.edit_text(
        text,
        reply_markup=theory_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "start_game")
async def start_game(callback: CallbackQuery):
    log_button_action(callback, "Начать / Пройти заново")

    user_id = callback.from_user.id
    reset_score(user_id)

    text = (
        "🎮 <b>Блок 1. Внезапность нападения</b>\n\n"
        "Июнь 1941 года. Разведка сообщает о возможном нападении Германии.\n\n"
        "Что ты сделаешь как командир?\n\n"
        "⭐ Твой счёт: 0/8"
    )

    await callback.message.edit_text(
        text,
        reply_markup=surprise_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "surprise_ready")
async def surprise_ready(callback: CallbackQuery):
    log_button_action(callback, "Привести войска в готовность")

    user_id = callback.from_user.id
    add_score(user_id, 2)
    score = get_score(user_id)

    text = (
        "✅ <b>Ты решил привести войска в готовность.</b>\n\n"
        "Это логичное решение. Если бы части заранее заняли оборонительные позиции, "
        "рассредоточили авиацию и подготовили связь, первые потери могли быть меньше.\n\n"
        "Но в реальности СССР до конца не хотел провоцировать Германию. "
        "Многие соединения встретили удар не полностью готовыми.\n\n"
        "Итог: в первые дни войны были огромные потери авиации, техники, складов "
        "и нарушена система управления войсками.\n\n"
        "⭐ За решение: +2\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Переходим к следующей проблеме."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: управление", callback_data="command_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "surprise_wait")
async def surprise_wait(callback: CallbackQuery):
    log_button_action(callback, "Ждать приказа")

    user_id = callback.from_user.id
    add_score(user_id, 0)
    score = get_score(user_id)

    text = (
        "⏳ <b>Ты решил ждать приказа.</b>\n\n"
        "Именно это во многом и произошло в реальности: многие командиры не могли "
        "действовать самостоятельно и ждали указаний сверху.\n\n"
        "Проблема была в том, что немецкое наступление развивалось очень быстро. "
        "Пока приказы доходили до частей, обстановка уже менялась.\n\n"
        "Итог: внезапность удара помогла Германии разрушить управление, уничтожить "
        "часть авиации на аэродромах и быстро продвинуться вглубь СССР.\n\n"
        "⭐ За решение: +0\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Переходим к следующей проблеме."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: управление", callback_data="command_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "command_block")
async def command_block(callback: CallbackQuery):
    log_button_action(callback, "Перешёл к блоку управления")

    user_id = callback.from_user.id
    score = get_score(user_id)

    text = (
        "🧭 <b>Блок 2. Ошибки управления</b>\n\n"
        "Твои войска под угрозой окружения. Немецкие танковые группы быстро "
        "обходят советские части с флангов.\n\n"
        "Что делать?\n\n"
        f"⭐ Твой счёт: {score}/8"
    )

    await callback.message.edit_text(
        text,
        reply_markup=command_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "command_retreat")
async def command_retreat(callback: CallbackQuery):
    log_button_action(callback, "Отступить, чтобы не попасть в окружение")

    user_id = callback.from_user.id
    add_score(user_id, 2)
    score = get_score(user_id)

    text = (
        "⬅️ <b>Ты решил отступить.</b>\n\n"
        "С военной точки зрения это могло бы спасти часть войск от окружения. "
        "Иногда своевременный отход важнее, чем удержание позиции любой ценой.\n\n"
        "Но в 1941 году советское командование часто требовало держаться, "
        "а разрешение на отход приходило слишком поздно.\n\n"
        "Из-за этого возникали крупные окружения, например под Минском и Киевом. "
        "СССР терял не только территорию, но и огромные массы людей, техники и вооружения.\n\n"
        "⭐ За решение: +2\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Переходим к следующей причине."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: репрессии", callback_data="repression_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "command_hold")
async def command_hold(callback: CallbackQuery):
    log_button_action(callback, "Держать позиции любой ценой")

    user_id = callback.from_user.id
    add_score(user_id, 0)
    score = get_score(user_id)

    text = (
        "🛡 <b>Ты решил держать позиции любой ценой.</b>\n\n"
        "Такой приказ выглядит мужественно, но в условиях быстрого немецкого "
        "наступления он часто приводил к катастрофе.\n\n"
        "Немецкие части обходили советские войска, замыкали кольцо окружения, "
        "после чего целые армии оказывались отрезанными от снабжения и управления.\n\n"
        "Так произошли тяжёлые окружения 1941 года, включая Минск и Киев.\n\n"
        "⭐ За решение: +0\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Переходим к следующей причине."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: репрессии", callback_data="repression_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "repression_block")
async def repression_block(callback: CallbackQuery):
    log_button_action(callback, "Перешёл к блоку репрессий")

    user_id = callback.from_user.id
    score = get_score(user_id)

    text = (
        "🎖 <b>Блок 3. Репрессии командного состава</b>\n\n"
        "Теперь вопрос о том, кто управляет армией.\n\n"
        "Какой командный состав лучше подготовлен к большой современной войне?\n\n"
        f"⭐ Твой счёт: {score}/8"
    )

    await callback.message.edit_text(
        text,
        reply_markup=repression_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "repression_old")
async def repression_old(callback: CallbackQuery):
    log_button_action(callback, "Опытные генералы")

    user_id = callback.from_user.id
    add_score(user_id, 2)
    score = get_score(user_id)

    text = (
        "🎖 <b>Ты выбрал опытных генералов.</b>\n\n"
        "Опыт командования очень важен: командир должен быстро принимать решения, "
        "понимать обстановку, координировать разные рода войск и не бояться ответственности.\n\n"
        "Но в СССР в конце 1930-х годов репрессии ударили по командному составу. "
        "Часть опытных военных была арестована, расстреляна или снята с должностей.\n\n"
        "В результате многие новые командиры получили высокие посты слишком быстро "
        "и не всегда были готовы к войне такого масштаба.\n\n"
        "⭐ За решение: +2\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Переходим к следующей причине."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: подготовка армии", callback_data="training_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "repression_new")
async def repression_new(callback: CallbackQuery):
    log_button_action(callback, "Новые командиры")

    user_id = callback.from_user.id
    add_score(user_id, 1)
    score = get_score(user_id)

    text = (
        "🧑‍✈️ <b>Ты выбрал новых командиров.</b>\n\n"
        "Новые командиры могли быть энергичными и преданными, но одной преданности "
        "недостаточно для управления огромной армией.\n\n"
        "После репрессий многие командные должности заняли люди, которым не хватало "
        "боевого и штабного опыта.\n\n"
        "Это усиливало страх ошибки, зависимость от приказов сверху и проблемы "
        "с самостоятельным принятием решений.\n\n"
        "⭐ За решение: +1\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Переходим к следующей причине."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: подготовка армии", callback_data="training_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "training_block")
async def training_block(callback: CallbackQuery):
    log_button_action(callback, "Перешёл к блоку подготовки армии")

    user_id = callback.from_user.id
    score = get_score(user_id)

    text = (
        "⚙️ <b>Блок 4. Подготовка армии и техника</b>\n\n"
        "У тебя есть танки, самолёты, артиллерия и большое количество солдат.\n\n"
        "Что важнее для победы?\n\n"
        f"⭐ Твой счёт: {score}/8"
    )

    await callback.message.edit_text(
        text,
        reply_markup=army_training_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "training_quantity")
async def training_quantity(callback: CallbackQuery):
    log_button_action(callback, "Главное — количество техники")

    user_id = callback.from_user.id
    add_score(user_id, 0)
    score = get_score(user_id)

    text = (
        "🔢 <b>Ты выбрал количество техники.</b>\n\n"
        "Количество важно, но само по себе оно не гарантирует победу.\n\n"
        "У СССР действительно было много техники, но были проблемы: "
        "нехватка связи, слабая координация, недостаток подготовленных экипажей, "
        "ремонтных служб, топлива и грамотного взаимодействия между танками, "
        "пехотой и авиацией.\n\n"
        "Поэтому техника часто терялась не только в бою, но и из-за поломок, "
        "нехватки снабжения и плохого управления.\n\n"
        "⭐ За решение: +0\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Теперь посмотрим на Германию."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: Германия", callback_data="germany_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "training_skill")
async def training_skill(callback: CallbackQuery):
    log_button_action(callback, "Главное — уметь использовать технику")

    user_id = callback.from_user.id
    add_score(user_id, 2)
    score = get_score(user_id)

    text = (
        "⚙️ <b>Ты выбрал умение использовать технику.</b>\n\n"
        "Это правильная логика. В современной войне важны не только танки и самолёты, "
        "но и связь, снабжение, ремонт, подготовка экипажей и взаимодействие частей.\n\n"
        "В 1941 году Красная армия находилась в процессе перестройки. "
        "Новые механизированные корпуса создавались, но не всегда были полностью "
        "укомплектованы и обучены.\n\n"
        "Поэтому даже наличие техники не всегда превращалось в реальную боевую силу.\n\n"
        "⭐ За решение: +2\n"
        f"⭐ Твой счёт: {score}/8\n\n"
        "Теперь посмотрим на Германию."
    )

    kb = InlineKeyboardBuilder()
    kb.button(text="➡️ Далее: Германия", callback_data="germany_block")
    kb.adjust(1)

    await callback.message.edit_text(
        text,
        reply_markup=kb.as_markup(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "germany_block")
async def germany_block(callback: CallbackQuery):
    log_button_action(callback, "Перешёл к блоку Германия")

    user_id = callback.from_user.id
    score = get_score(user_id)

    text = (
        "🇩🇪 <b>Блок 5. Сила Германии</b>\n\n"
        "Проблемы СССР были важны, но нельзя забывать и о силе противника.\n\n"
        "Германия к 1941 году уже имела опыт войны в Европе. Немецкая армия "
        "использовала тактику блицкрига: быстрые удары танковых групп, поддержку "
        "авиации, окружение противника и разрушение управления.\n\n"
        "Главная идея блицкрига — не просто двигаться вперёд, а быстро ломать "
        "систему обороны противника.\n\n"
        "Поэтому первые поражения СССР объясняются не одной ошибкой, а сочетанием "
        "нескольких факторов.\n\n"
        f"⭐ Твой счёт: {score}/8"
    )

    await callback.message.edit_text(
        text,
        reply_markup=germany_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "final")
async def final(callback: CallbackQuery):
    log_button_action(callback, "Перешёл к итогу")

    user_id = callback.from_user.id
    score = get_score(user_id)

    if score >= 7:
        result_text = "Отличный результат. Ты действовал как осторожный и грамотный командир."
    elif score >= 4:
        result_text = "Нормальный результат. Часть решений была верной, но были спорные моменты."
    else:
        result_text = "Слабый результат. Решения часто приводили бы к большим потерям."

    text = (
        "🏁 <b>Итог: почему СССР терпел неудачи в 1941–1942 гг.</b>\n\n"
        "Основные причины поражений:\n\n"
        "1. <b>Внезапность нападения</b>\n"
        "СССР не успел полностью подготовить войска к первому удару.\n\n"
        "2. <b>Ошибки управления</b>\n"
        "Связь, координация и приказы часто не соответствовали быстро меняющейся обстановке.\n\n"
        "3. <b>Репрессии командного состава</b>\n"
        "Армия потеряла часть опытных командиров, а новые руководители не всегда были готовы.\n\n"
        "4. <b>Слабая подготовка армии</b>\n"
        "Было много людей и техники, но не хватало слаженности, опыта, связи и снабжения.\n\n"
        "5. <b>Сила Германии</b>\n"
        "Германия имела опыт войны, применяла блицкриг и быстро создавала окружения.\n\n"
        "📌 <b>Главный вывод:</b>\n"
        "Неудачи СССР в 1941–1942 гг. были вызваны не одной причиной, а сочетанием "
        "внезапности, управленческих ошибок, кадровых проблем, слабой подготовки "
        "и высокого уровня немецкой армии.\n\n"
        f"⭐ <b>Твой итоговый счёт: {score}/8</b>\n"
        f"{result_text}"
    )

    await callback.message.edit_text(
        text,
        reply_markup=final_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "memo")
async def memo(callback: CallbackQuery):
    log_button_action(callback, "Открыл финальную памятку")

    text = (
        "📋 <b>Финальная памятка</b>\n\n"
        "<b>Причина → проявление → последствие</b>\n\n"
        "1. <b>Внезапность нападения</b>\n"
        "Войска не были полностью приведены в боевую готовность → "
        "большие потери авиации, техники, складов и связи в первые дни войны.\n\n"
        "2. <b>Ошибки управления</b>\n"
        "Приказы запаздывали, связь работала плохо, командиры часто ждали указаний сверху → "
        "войска попадали в окружение и теряли управление.\n\n"
        "3. <b>Репрессии командного состава</b>\n"
        "Часть опытных командиров была уничтожена или снята с должностей → "
        "новым командирам не всегда хватало опыта для управления большой современной армией.\n\n"
        "4. <b>Слабая подготовка армии</b>\n"
        "Техника была, но не хватало связи, снабжения, ремонта, топлива и обученных экипажей → "
        "боевая мощь Красной армии использовалась не полностью.\n\n"
        "5. <b>Сила Германии</b>\n"
        "Немецкая армия имела опыт войны в Европе и применяла блицкриг → "
        "быстрые танковые удары, поддержка авиации и окружения ломали оборону СССР.\n\n"
    )

    await callback.message.edit_text(
        text,
        reply_markup=memo_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data == "quiz_start")
async def quiz_start(callback: CallbackQuery):
    log_button_action(callback, "Начал мини-викторину")

    user_id = callback.from_user.id
    reset_quiz_score(user_id)

    text = (
        "🧠 <b>Мини-викторина</b>\n\n"
        "Сейчас будет 5 вопросов по теме.\n"
        "За каждый правильный ответ — 1 балл.\n\n"
        "<b>Вопрос 1/5</b>\n\n"
        "Что сильнее всего мешало управлению войсками СССР в первые месяцы войны?"
    )

    await callback.message.edit_text(
        text,
        reply_markup=quiz_q1_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data.in_(["quiz_1_right", "quiz_1_wrong_1", "quiz_1_wrong_2"]))
async def quiz_q1(callback: CallbackQuery):
    log_button_action(callback, "Ответил на вопрос 1 викторины")

    user_id = callback.from_user.id

    if callback.data == "quiz_1_right":
        add_quiz_score(user_id, 1)
        result = "✅ Верно. Главная проблема — слабая координация и запаздывание решений."
    else:
        result = "❌ Неверно. Правильный ответ: быстро меняющаяся обстановка и слабая координация."

    text = (
        f"{result}\n\n"
        "<b>Вопрос 2/5</b>\n\n"
        "Почему большое количество техники не гарантировало победу Красной армии?"
    )

    await callback.message.edit_text(
        text,
        reply_markup=quiz_q2_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data.in_(["quiz_2_right", "quiz_2_wrong_1", "quiz_2_wrong_2"]))
async def quiz_q2(callback: CallbackQuery):
    log_button_action(callback, "Ответил на вопрос 2 викторины")

    user_id = callback.from_user.id

    if callback.data == "quiz_2_right":
        add_quiz_score(user_id, 1)
        result = "✅ Верно. Технику нужно уметь применять, обслуживать и снабжать."
    else:
        result = "❌ Неверно. Правильный ответ: не хватало связи, топлива, ремонта и подготовки."

    text = (
        f"{result}\n\n"
        "<b>Вопрос 3/5</b>\n\n"
        "Как репрессии конца 1930-х годов повлияли на Красную армию?"
    )

    await callback.message.edit_text(
        text,
        reply_markup=quiz_q3_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data.in_(["quiz_3_right", "quiz_3_wrong_1", "quiz_3_wrong_2"]))
async def quiz_q3(callback: CallbackQuery):
    log_button_action(callback, "Ответил на вопрос 3 викторины")

    user_id = callback.from_user.id

    if callback.data == "quiz_3_right":
        add_quiz_score(user_id, 1)
        result = "✅ Верно. Репрессии ослабили опытный командный состав."
    else:
        result = "❌ Неверно. Правильный ответ: репрессии ударили по опыту командного состава."

    text = (
        f"{result}\n\n"
        "<b>Вопрос 4/5</b>\n\n"
        "Что было характерно для немецкой тактики блицкрига?"
    )

    await callback.message.edit_text(
        text,
        reply_markup=quiz_q4_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data.in_(["quiz_4_right", "quiz_4_wrong_1", "quiz_4_wrong_2"]))
async def quiz_q4(callback: CallbackQuery):
    log_button_action(callback, "Ответил на вопрос 4 викторины")

    user_id = callback.from_user.id

    if callback.data == "quiz_4_right":
        add_quiz_score(user_id, 1)
        result = "✅ Верно. Блицкриг строился на быстром прорыве и окружении противника."
    else:
        result = "❌ Неверно. Правильный ответ: быстрые удары танков, авиации и окружения."

    text = (
        f"{result}\n\n"
        "<b>Вопрос 5/5</b>\n\n"
        "Какой главный вывод можно сделать о причинах неудач СССР в 1941–1942 гг.?"
    )

    await callback.message.edit_text(
        text,
        reply_markup=quiz_q5_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


@dp.callback_query(F.data.in_(["quiz_5_right", "quiz_5_wrong_1", "quiz_5_wrong_2"]))
async def quiz_q5(callback: CallbackQuery):
    log_button_action(callback, "Ответил на вопрос 5 викторины")

    user_id = callback.from_user.id

    if callback.data == "quiz_5_right":
        add_quiz_score(user_id, 1)
        result = "✅ Верно. Причины были комплексными."
    else:
        result = "❌ Неверно. Правильный ответ: неудачи были вызваны сочетанием нескольких причин."

    score = get_quiz_score(user_id)

    if score == 5:
        final_text = "Отлично. Ты уверенно понял тему."
    elif score >= 3:
        final_text = "Хороший результат. Основную логику ты понял."
    else:
        final_text = "Стоит ещё раз прочитать теорию и памятку."

    text = (
        f"{result}\n\n"
        "🏁 <b>Викторина завершена</b>\n\n"
        f"Твой результат: <b>{score}/5</b>\n"
        f"{final_text}"
    )

    await callback.message.edit_text(
        text,
        reply_markup=quiz_result_keyboard(),
        parse_mode="HTML"
    )

    await callback.answer()


async def main():
    logger.info("Бот запущен")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())