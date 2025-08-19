from telebot import TeleBot, types

bot = TeleBot("")


@bot.message_handler(commands=['start'])
def star(msg: types.Message):
    tugma = types.ReplyKeyboardMarkup(resize_keyboard=True)
    t1 = types.KeyboardButton(text='Python')
    tugma.add(t1)
    bot.send_message(msg.from_user.id, "Salom siz biznig botimizda python organishingiz mumkin", reply_markup=tugma)


@bot.message_handler(func=lambda message: message.text == 'Python')
def func_won(msg: types.Message):
    bot.send_message(msg.from_user.id, 'Salom python dasturlash tilini organish uchun 1 darsdan korib borishingiz ni maslahat beraman')


@bot.message_handler(func=lambda message: message.text == '1')
def func_thir(msg: types.Message):
    bot.send_message(msg.from_user.id, 'https://www.youtube.com/watch?v=ZqFjXM8k-PY&list=PLwsopmzfbOn9Lw5D7a26THpBDgAma1Sus')


@bot.message_handler(func=lambda message: message.text == '2')
def func_thr(msg: types.Message):
    bot.send_message(msg.from_user.id, 'https://www.youtube.com/watch?v=nitlLnbp7ak&list=PLwsopmzfbOn9Lw5D7a26THpBDgAma1Sus&index=2')


@bot.message_handler(func=lambda message: message.text == '3')
def func_uz(msg: types.Message):
    bot.send_message(msg.from_user.id, 'https://www.youtube.com/watch?v=fTaLQKNuOXU&list=PLwsopmzfbOn9Lw5D7a26THpBDgAma1Sus&index=3')


@bot.message_handler(func=lambda message: message.text == '4')
def func_zk(msg: types.Message):
    bot.send_message(msg.from_user.id, 'https://www.youtube.com/watch?v=xforSDte5-4&list=PLwsopmzfbOn9Lw5D7a26THpBDgAma1Sus&index=4')



bot.polling()