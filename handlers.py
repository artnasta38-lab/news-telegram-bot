from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart
from news import NewsAPIService
from config import config
from keyboards import get_main_keyboard

router = Router()
news_service = NewsAPIService(config.NEWS_API_KEY)

async def send_news_list(message: Message, articles: list, topic: str):
    if not articles:
        await message.answer(f"❌ Новости {topic} не найдены")
        return

    text = f"📰 Последние новости: {topic}\n\n"
    for i, (title, desc, url, source) in enumerate(articles, 1):
        text += f"{i}. <b>{title[:80]}...</b>\n"
        text += f"📢 <i>{source}</i>\n"
        text += f"{desc[:100]}...\n"
        text += f"<a href='{url}'>Читать →</a>\n\n"

    await message.answer(text, parse_mode="HTML", disable_web_page_preview=False)


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "📰 <b>Вас приветствует новостной бот!Чтобы получить новости введите соответствующую команду или самостаятельно введите тему новости!</b>\n\n"
        "🟢 /news python\n"
        "🟢 /news_it\n"
        "🟢 /news_ru\n"
        "🟢 Кнопки ниже 👇",
        parse_mode="HTML",
        reply_markup=get_main_keyboard()
    )


@router.message(Command("news"))
async def news_handler(message: Message):
    args = message.text.split(maxsplit=1)
    if len(args) < 2:
        return await message.answer("❌ Укажите тему: <code>/news python</code>", parse_mode="HTML")

    await message.answer("🔄 Ищу новости...")
    articles = await news_service.get_news(args[1])
    await send_news_list(message, articles, args[1].title())


@router.message(Command("news_it"))
async def news_it(message: Message):
    await message.answer("🔄 Ищу IT новости...")
    articles = await news_service.get_category_news("technology")
    await send_news_list(message, articles, "IT")


@router.message(Command("news_ru"))
async def news_ru(message: Message):
    await message.answer("🔄 Ищу новости России...")
    articles = await news_service.get_category_news("russia")
    await send_news_list(message, articles, "Россия")


@router.message(F.text == "📰 IT и технологии")
async def btn_it_news(message: Message):
    articles = await news_service.get_category_news("technology")
    await send_news_list(message, articles, "IT новости")


@router.message(F.text == "🇷🇺 Россия")
async def btn_ru_news(message: Message):
    articles = await news_service.get_category_news("russia")
    await send_news_list(message, articles, "Россия")


@router.message(F.text == "⚽ Спорт")
async def btn_sport_news(message: Message):
    articles = await news_service.get_category_news("sports")
    await send_news_list(message, articles, "Спорт")


@router.message(F.text == "🔍 Поиск новостей")
async def btn_search_news(message: Message):
    await message.answer(
        "🔍 Введите тему поиска:\n"
        "Например: <code>python</code> или <code>ИИ</code>",
        parse_mode="HTML"
    )

@router.message(F.text == "🌍 Мир")
async def btn_world_news(message: Message):
    articles = await news_service.get_category_news("general")
    await send_news_list(message, articles, "Мировые новости")

@router.message(F.text == "❓ Помощь")
async def help_handler(message:Message):
    await message.answer("💬 Как пользоваться ботом:\n\n"
        "• Нажмите на кнопку — получите новости по теме\n"
        "• Или введите любое слово: <code>нейросети</code>, <code>хоккей</code>\n"
        "• Используйте команды: /news_it, /news_ru, /news тема",
        parse_mode="HTML"
    )

@router.message(F.text, ~F.text.startswith("/"))
async def any_text_handler(message: Message):
    await message.answer("🔄 Ищу новости...")
    articles = await news_service.get_news(message.text)
    await send_news_list(message, articles, message.text.title())
