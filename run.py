import telebot
import instaloader
import os
from telebot import types

# --- কনফিগারেশন ---
# আপনার দেওয়া বট টোকেনটি এখানে বসানো হয়েছে
API_TOKEN = '8704429346:AAGQSfZ33JLylJEiseR1C-K3LcWDohc81Ls'
bot = telebot.TeleBot(API_TOKEN)
L = instaloader.Instaloader()

# --- আপনার ব্র্যান্ডিং ---
BRAND_NAME = "EASY EARN WITH ATIK"
MY_CHANNEL = "https://t.me/easy_earn_with_Atik"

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

    # স্ক্রিনশটের মতো বাটন লেআউট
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
        msg = bot.send_message(message.chat.id, "আপনার Instagram ইউজারনেম এবং পাসওয়ার্ড পাঠান এই ফরম্যাটে:\n\n`username:password`", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_login)
    
    elif message.text == "📢 Join Channel":
        url_markup = types.InlineKeyboardMarkup()
        url_btn = types.InlineKeyboardButton("Click to Join", url=MY_CHANNEL)
        url_markup.add(url_btn)
        bot.send_message(message.chat.id, "আমাদের অফিশিয়াল চ্যানেলে জয়েন করুন:", reply_markup=url_markup)

    elif message.text == "🔄 Restart All":
        send_welcome(message)

    elif message.text == "🛠 More Tools":
        bot.send_message(message.chat.id, "এই ফিচারটি শীঘ্রই আসবে!")

    elif ":" in message.text: # কেউ যদি সরাসরি টেক্সট পাঠায়
        process_login(message)

def process_login(message):
    try:
        # ইউজারনেম ও পাসওয়ার্ড আলাদা করা
        data = message.text.split(":")
        if len(data) != 2:
            bot.reply_to(message, "ভুল ফরম্যাট! দয়া করে `user:pass` এভাবে পাঠান।")
            return

        user = data[0].strip()
        pw = data[1].strip()
        
        status_msg = bot.send_message(message.chat.id, "কুকি জেনারেট হচ্ছে, দয়া করে অপেক্ষা করুন...")
        
        # লগইন এবং কুকি সেশন ফাইল তৈরি
        L.login(user, pw)
        session_file = f"session_{user}"
        L.save_session_to_file(filename=session_file)
        
        # ইউজারকে ফাইল পাঠানো
        with open(session_file, 'rb') as f:
            bot.send_document(
                message.chat.id, f, 
                caption=f"✅ কুকি জেনারেট সফল হয়েছে!\n\n👤 User: {user}\n🔥 Powered by: {BRAND_NAME}"
            )
        
        bot.delete_message(message.chat.id, status_msg.message_id)
        os.remove(session_file) # কাজ শেষ হলে ফাইলটি ডিলেট করা

    except Exception as e:
        bot.send_message(message.chat.id, f"❌ লগইন ব্যর্থ হয়েছে!\nকারণ: {str(e)}\n\nসঠিক তথ্য দিয়ে আবার চেষ্টা করুন।")

print(f"{BRAND_NAME} Bot is Running...")
bot.polling()
