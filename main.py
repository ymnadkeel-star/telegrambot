import telebot
from telebot import types

bot = telebot.TeleBot("8356858425:AAGYfk6XZ5AoBTT6N6213zb-QFIC-tSOYOU")  # حطي توكن البوت هنا

# متغير لتخزين عدد لايكات لكل مستخدم
likes = {}

# متغير لتخزين عدد الرسائل لكل مستخدم
messages_count = {}

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user = message.from_user
    chat_id = message.chat.id

    # عدّاد الرسائل لكل مستخدم
    if user.id not in messages_count:
        messages_count[user.id] = 0
    messages_count[user.id] += 1

    # إذا كتب "ا" فقط
    if message.text.strip() == "ا":
        # حاول نجيب صورة المستخدم
        try:
            photos = bot.get_user_profile_photos(user.id)
            if photos.total_count > 0:
                photo_file_id = photos.photos[0][-1].file_id
            else:
                photo_file_id = None
        except:
            photo_file_id = None

        # نص المعلومات مع بداية الرسالة اللي طلبتيها
        text = f"""
اححح نار ودخان يا رفيقي🔥🔥
👤 الاسم: {user.first_name}
🔗 اليوزر: @{user.username if user.username else 'لا يوجد'}
🆔 الآيدي: {user.id}
💬 عدد الرسائل: {messages_count[user.id]}
⭐ النقاط: {messages_count[user.id] * 10}  
💖 عدد اللايكات: {likes.get(user.id, 0)}
"""

        # لوحة الأزرار
        keyboard = types.InlineKeyboardMarkup()
        # زر يفتح الملف الشخصي
        keyboard.add(types.InlineKeyboardButton("👤 الملف الشخصي", url=f"tg://user?id={user.id}"))
        # زر قلب لللايك
        keyboard.add(types.InlineKeyboardButton("❤️ لايك", callback_data=f"like_{user.id}"))

        # إرسال الصورة إذا موجودة
        if photo_file_id:
            bot.send_photo(chat_id, photo_file_id, caption=text, reply_markup=keyboard)
        else:
            bot.send_message(chat_id, text, reply_markup=keyboard)


# التعامل مع أزرار اللايك
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    data = call.data
    if data.startswith("like_"):
        user_id = int(data.split("_")[1])
        if user_id not in likes:
            likes[user_id] = 0
        likes[user_id] += 1
        bot.answer_callback_query(call.id, f"❤️ +1 لايك! المجموع: {likes[user_id]}")
        # تحديث الرسالة مع العدد الجديد (اختياري)
        try:
            bot.edit_message_caption(
                caption=f"اححح نار ودخان يا رفيقي🔥🔥\n{call.message.caption.splitlines()[1]}\n💖 عدد اللايكات: {likes[user_id]}",
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                reply_markup=call.message.reply_markup
            )
        except:
            pass

bot.infinity_polling()