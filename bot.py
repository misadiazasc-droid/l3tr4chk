import os
import re
from collections import Counter
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hola! Soy *l3tr4chk*.\n\n"
        "Envíame cualquier texto y te digo:\n"
        "• Conteo de letras\n"
        "• Letras más frecuentes\n"
        "• Palabras únicas\n\n"
        "Usa /help para más info.",
        parse_mode="Markdown",
    )


async def help_cmd(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "*Comandos disponibles:*\n"
        "/start — Bienvenida\n"
        "/help — Esta ayuda\n"
        "/stats `<texto>` — Análisis detallado\n\n"
        "O simplemente envía un texto directamente.",
        parse_mode="Markdown",
    )


def analyze(text: str) -> dict:
    letters = re.findall(r"[a-záéíóúüñA-ZÁÉÍÓÚÜÑ]", text)
    words = re.findall(r"\b\w+\b", text.lower())
    freq = Counter(l.lower() for l in letters)
    top = freq.most_common(5)
    return {
        "chars": len(text),
        "letters": len(letters),
        "words": len(words),
        "unique_words": len(set(words)),
        "top": top,
    }


def format_report(data: dict) -> str:
    top_str = "  ".join(f"`{l}`×{n}" for l, n in data["top"])
    return (
        f"📊 *Análisis de texto*\n\n"
        f"• Caracteres totales: `{data['chars']}`\n"
        f"• Letras: `{data['letters']}`\n"
        f"• Palabras: `{data['words']}`\n"
        f"• Palabras únicas: `{data['unique_words']}`\n"
        f"• Top letras: {top_str}"
    )


async def stats_cmd(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    text = " ".join(ctx.args)
    if not text:
        await update.message.reply_text("Uso: /stats <texto>")
        return
    await update.message.reply_text(format_report(analyze(text)), parse_mode="Markdown")


async def handle_text(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if len(text) < 3:
        await update.message.reply_text("Envía al menos 3 caracteres.")
        return
    await update.message.reply_text(format_report(analyze(text)), parse_mode="Markdown")


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN no está definido en .env")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("stats", stats_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    print("Bot iniciado...")
    app.run_polling()


if __name__ == "__main__":
    main()
