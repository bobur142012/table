import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

TOKEN = "8545438374:AAHUKV8acELVv94f8Rv3XK19AiU1gr-6K94"
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer("Bu bota kunlik darslarni ko'rsangiz bo'ladi!")
    await message.reply("Sizga qaysi kuning darsliklari kerak!")

@dp.message(F.text == "dushanba")
async def dushanba_dars(message: Message):
    await message.answer("1.Kelajak soati 2.Fizika 3.Chizish 4.Ingliz tili 5.Geografiya 6.Algebra")    

@dp.message(F.text == "seshanba")
async def seshanba_dars(message: Message):
    await message.answer("1.Musiqa 2.Jismoniy tarbiya 3.Tarbiya 4.O'zbekiston tarixi 5.Ximiya 6.Algebra")

@dp.message(F.text == "chorshanba")
async def chorshanba_dars(message: Message):
    await message.answer("1.Adabiyot 2.Rus tili 3.Jismoniy tarbiya 4.Geometriya 5.Ona tili 6.Ingliz tili")

@dp.message(F.text == "payshanba")
async def payshanba_dars(message: Message):
    await message.answer("1.Ximiya 2.Adabiyot 3.Ona tili 4.Geografiya 5.Biologiya 6.Ingliz tili")

@dp.message(F.text == "juma")
async def juma_dars(message: Message):
    await message.answer("1.Fizika 2.Ona tili 3.Biologiya 4.Texnologiya 5.Texnologiya 6.Ingliz tili")

@dp.message(F.text == "shanba")
async def shanba_dars(message: Message):
    await message.answer("1.O'zbekiston tarixi 2.Dunyo tarixi 3.Rus tili 4.Ingliz tili 5.Informatika 6.Algebra")

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    print("Bot is running")
    asyncio.run(main())