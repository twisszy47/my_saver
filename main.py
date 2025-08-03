import os
import time
import yt_dlp
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from dotenv import load_dotenv


load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")


async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom 🖐\nMenga instagramdan,TikTok,Youtube video linkini yubor.\nMen yuklab Beraman📥"
    )


async def download_video(update:Update, context:ContextTypes.DEFAULT_TYPE):
    url = update.message.text

    await update.message.reply_text('⏳ Video yuklanmoqda, kuting...')


    try:
        file_name = f"video_{int(time.time())}.mp4"
        ydl_opts ={
            'outtmpl':file_name,
            'format':'mp4',
            'noplaylist': True,
            'quiet':True

        }


        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        if os.path.getsize(file_name) > 50 * 1024 * 1024:
            await update.message.reply_text("❌ Video juda katta (50MB dan oshadi)")
            return

        with open(file_name, "rb") as video:
            await update.message.reply_video(video=video)

    except Exception as e:
        await update.message.reply_text(f"❌ Xatolik: {str(e)}")

    finally:
        if os.path.exists(file_name):
            os.remove(file_name)


app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, download_video))

app.run_polling()