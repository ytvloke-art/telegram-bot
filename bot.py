import telebot
from telebot import types

TOKEN = "9070851147:AAFwNqJuEBaZe1aC0hKjdNUdXZ5YitDx-PQ"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("💼 Our Services")
    btn2 = types.KeyboardButton("💰 Pricing")
    btn3 = types.KeyboardButton("📞 Book a Consultation")
    markup.add(btn1, btn2, btn3)
    
    bot.send_message(
        message.chat.id,
        f"Hello, {message.from_user.first_name}! 👋\n\nWelcome to our Digital Agency Bot. How can we help grow your business today?",
        reply_markup=markup
    )

@bot.message_handler(content_types=['text'])
def handle_text(message):
    if message.text == "💼 Our Services":
        bot.send_message(message.chat.id, "✅ Custom Telegram Bots\n✅ AI Integration\n✅ Web Development\n✅ Business Automation")
    elif message.text == "💰 Pricing":
        bot.send_message(message.chat.id, "🔹 Basic Bot: $100\n🔹 AI Smart Bot: $250\n🔹 Full Automation: $500+")
    elif message.text == "📞 Book a Consultation":
        msg = bot.send_message(message.chat.id, "Please send your name and phone number or @username. Our manager will contact you shortly!")
        bot.register_next_step_handler(msg, save_lead)

def save_lead(message):
    bot.send_message(message.chat.id, "✅ Thank you! Your request has been received. We will contact you soon.")
    print(f"NEW CLIENT LEAD: {message.text}")

print("Bot is running...")
bot.polling(none_stop=True)
