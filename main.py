import telebot
from telebot import types
bot = telebot.TeleBot("8216229862:AAEbl7dz_NnrB2R0Qk76ctMNayAXFbfEAuo")
@bot.message_handler(commands=['start'])
def main(message):
    markup = types.InlineKeyboardMarkup()
    btn2 = types.InlineKeyboardButton("VAPE", callback_data='1')
    btn3 = types.InlineKeyboardButton("ENERGY", callback_data="2")
    markup.row(btn2, btn3)
    btn1 = types.InlineKeyboardButton("Отзывы", url="https://t.me/VAPMSHOP_otzivi")
    markup.row(btn1)
    bot.send_message(message.chat.id, "Привет, мы рады видеть вас в нашем магазине!!! Здесь вы можете купить вейп или энергетик. Все безопасно, а главное быстро." , reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == '1':
        markup = types.InlineKeyboardMarkup()
        btn3 = types.InlineKeyboardButton("Вейп", callback_data="3")
        btn4 = types.InlineKeyboardButton("Ашка", callback_data="4")
        markup.row(btn3,btn4)
        bot.send_message(call.message.chat.id, call.message.text, reply_markup=markup)
    elif call.data == '2':
        markup = types.InlineKeyboardMarkup()
        btn5 = types.InlineKeyboardButton("RED BULL", url="https://t.me/VAPMSHOP_VI")
        btn6 = types.InlineKeyboardButton("ADRENALINE", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn5, btn6)
        btn7 = types.InlineKeyboardButton("TORNADO", url="https://t.me/VAPMSHOP_VI")
        btn8 = types.InlineKeyboardButton("BURN", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn7, btn8)
        btn9 = types.InlineKeyboardButton("FLASH", url="https://t.me/VAPMSHOP_VI")
        btn10 = types.InlineKeyboardButton("LIT ENERGY", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn9, btn10)
        bot.send_message(call.message.chat.id, call.message.text, reply_markup=markup)
def callback2(calll):
    if calll.data == '3':
        markup = types.InlineKeyboardMarkup()
        btn11 = types.InlineKeyboardButton("PASITO 2", url="https://t.me/VAPMSHOP_VI")
        btn12 = types.InlineKeyboardButton("XROS 5", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn11, btn12)
        btn13 = types.InlineKeyboardButton("XROS 5 mini", url="https://t.me/VAPMSHOP_VI")
        btn14 = types.InlineKeyboardButton("XROS 4", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn13, btn14)
        btn15 = types.InlineKeyboardButton("XROS 4 mini", url="https://t.me/VAPMSHOP_VI")
        btn16 = types.InlineKeyboardButton("AEGIS HERO 5", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn15, btn16)
        bot.send_message(calll.message.chat.id, calll.message.text, reply_markup=markup)
    elif calll.data == '4':
        markup = types.InlineKeyboardMarkup()
        btn17 = types.InlineKeyboardButton("WAKA", url="https://t.me/VAPMSHOP_VI")
        btn18 = types.InlineKeyboardButton("ELFBAR", url="https://t.me/VAPMSHOP_VI")
        markup.row(btn17, btn18)
        bot.send_message(calll.message.chat.id, calll.message.text, reply_markup=markup)






bot.polling(none_stop=True)
