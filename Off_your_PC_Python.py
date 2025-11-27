import config_reader
from config_reader import *

@disp.callback_query(F.data == "off_your_PC")
async def off_your_PC(callback: types.CallbackQuery):
    await callback.answer()
    os.system('shutdown -s -t 0');

@disp.message(Command("start")) # Первый запуск бота 
async def cmd_start(message: Message, state: FSMContext):
    try:
        await message.delete()
    except:
        pass
    if(message.from_user.id == diana_tg_id):
        builder = InlineKeyboardBuilder()
        builder.add(InlineKeyboardButton(
            text="Выключить ПК",
            callback_data="off_your_PC")
        )
        await message.answer(
            "Нажми на кнопку, чтобы выключить ПК ",
            reply_markup=builder.as_markup()
        )
    else:
        await message.answer("Вы не Диана!")

@disp.message() #Любая фраза вне контекста бота
async def any_message(message: Message):
    await message.delete()
    
#--------------------------------------------------------------------

# Запуск процесса поллинга  новых апдейтов (поиск обновлений от новых задач) // Polling, или опрос, – это процесс, при котором клиентский скрипт периодически отправляет запросы к серверу для проверки наличия новой инфы. 
async def main():
    await disp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
