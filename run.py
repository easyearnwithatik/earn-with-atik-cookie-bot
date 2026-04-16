import telebot
import instaloader
import os
from telebot import types

# --- কনফিগারেশন ---
API_TOKEN = '8704429346:AAGQSfZ33JLylJEiseR1C-K3LcWDohc81Ls'
bot = telebot.TeleBot(API_TOKEN)
L = instaloader.Instaloader()

BRAND_NAME = "EASY EARN WITH ATIK"
MY_CHANNEL = "https://t.me/easy_earn_with_Atik"

user_dict = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f" 🛡 {BRAND_NAME} - Cookies Extractor\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"👋 স্বাগতম!\n\n"
        f"⚡ এখানে আপনি সহজেই কুকিজ এক্সট্রাক্ট করতে পারবেন\n\n"
        f"🔱 SYSTEM: ACTIVE MODE\n\n"
        f"📌 নিচের বাটনগুলো থেকে একটি অপশন নির্বাচন করুন 👇\n"
        f"━━━━━━━━━━━━━━━━━━━━━\n"
        f"💡 Powered by {BRAND_NAME}"
    )
    markup = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = types.KeyboardButton("🔑 Extract Cookies")
    btn2 = types.KeyboardButton("🛠 More Tools")
    btn3 = types.KeyboardButton("🔄 Restart All")
    btn4 = types.KeyboardButton("📢 Join Channel")
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, welcome_text, reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    if message.text == "🔑 Extract Cookies":
        msg = bot.send_message(message.chat.id, "👤 আপনার Instagram ইউজারনেম দিন:")
        bot.register_next_step_handler(msg, get_username)
    elif message.text == "📢 Join Channel":
        url_markup = types.InlineKeyboardMarkup()
        url_btn = types.InlineKeyboardButton("Click to Join", url=MY_CHANNEL)
        url_markup.add(url_btn)
        bot.send_message(message.chat.id, "আমাদের অফিশিয়াল চ্যানেলে জয়েন করুন:", reply_markup=url_markup)
    elif message.text == "🔄 Restart All":
        send_welcome(message)

def get_username(message):
    chat_id = message.chat.id
    user_dict[chat_id] = {'username': message.text}
    msg = bot.send_message(chat_id, f"🔑 এবার **{message.text}** আইডির পাসওয়ার্ড দিন:")
    bot.register_next_step_handler(msg, get_password)

def get_password(message):
    chat_id = message.chat.id
    password = message.text
    username = user_dict[chat_id]['username']
    status_msg = bot.send_message(chat_id, "⏳ কুকি জেনারেট হচ্ছে...")
    try:
        L.login(username, password)
        session_file = f"session_{username}"
        L.save_session_to_file(filename=session_file)
        with open(session_file, 'rb') as f:
            bot.send_document(chat_id, f, caption=f"✅ সফল হয়েছে!\n👤 User: {username}\n🔥 By: {BRAND_NAME}")
        os.remove(session_file)
    except Exception as e:
        bot.send_message(chat_id, f"❌ ভুল হয়েছে: {str(e)}")
    finally:
        bot.delete_message(chat_id, status_msg.message_id)
        if chat_id in user_dict: del user_dict[chat_id]

bot.polling()
