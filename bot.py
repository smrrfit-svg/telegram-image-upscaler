from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler
import requests
from PIL import Image
from io import BytesIO
import os

TOKEN = os.getenv("TELEGRAM_TOKEN", "8950056468:AAE8IkUXA3q3nyGZi2i5Q6nyTc46DizR_qE")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 Namaste! Mujhe koi bhi photo bhejo, main use 4K mein upscale kar dunga! 🚀"
    )

async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        await update.message.reply_text("⏳ Processing... thoda wait karo")
        
        photo = update.message.photo[-1]
        file = await context.bot.get_file(photo.file_id)
        photo_bytes = await file.download_as_bytearray()
        
        upscaled_image = upscale_image(photo_bytes)
        
        if upscaled_image:
            await update.message.reply_photo(
                photo=upscaled_image,
                caption="✨ 4K Upscaled! Kaisa laga?"
            )
        else:
            await update.message.reply_text("❌ Upscaling fail! Try another image")
            
    except Exception as e:
        await update.message.reply_text(f"Error: {str(e)}")

def upscale_image(image_bytes):
    try:
        img = Image.open(BytesIO(image_bytes))
        new_size = (img.width * 2, img.height * 2)
        img = img.resize(new_size, Image.Resampling.LANCZOS)
        
        output = BytesIO()
        img.save(output, format='PNG', quality=95)
        output.seek(0)
        return output
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    print("🤖 Bot started!")
    app.run_polling()

if __name__ == '__main__':
    main()
