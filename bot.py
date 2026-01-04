import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from openai import AsyncClient


TOKEN = "8262052235:AAGK3-PfFe5AsXt5vBpOoWVg6QuGjdQ9a3g"
AI_TOKEN = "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"

dp = Dispatcher()

async def generate_response(prompt):
    client = AsyncClient(
        base_url="https://openrouter.ai/api/v1",
        api_key=AI_TOKEN,
    )

    completion = await client.chat.completions.create(
        extra_body={},
        model="deepseek/deepseek-v3.2-exp",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return completion.choices[0].message.content

    
@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Привет! Я бот, который отвечает на твои сообщения с помощью нейросети.\n" 
                         f"Просто напиши мне что-нибудь!")



@dp.message()
async def echo_handler(message: Message) -> None:
    msg = await message.answer('Нейросеть генерирует ответ...')
    response = await generate_response(message.text)
    msg.delete()
    await message.answer(f'{response}')

 
async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)



if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())