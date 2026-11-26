import os
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

def new_ticket():
    return random.randint(100000, 999999)

async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "عزيزي المستخدم، أهلاً بك في دعم 1XBET FIXER.\n\n"
        "يرجى اختيار نوع المشكلة من القائمة (Menu) أو إرسال أحد الأوامر التالية:\n"
        "/info - القائمة والمعلومات\n"
        "/deposit - مشكلة إيداع\n"
        "/withdraw - مشكلة سحب أموال\n"
        "/email - مشاكل البريد الإلكتروني وربط الحساب\n"
        "/other - مشكلة أخرى"
    )
    await update.message.reply_text(text)

async def info_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "القائمة الرئيسية للدعم:\n"
        "• /deposit : مشكلة إيداع\n"
        "• /withdraw : مشكلة سحب أموال\n"
        "• /email : مشاكل البريد الإلكتروني وربط الحساب\n"
        "• /other : مشكلة أخرى\n\n"
        "اختر الأمر المناسب ليتم تزويدك بالتعليمات المطلوبة."
    )
    await update.message.reply_text(text)

async def withdraw_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ticket = new_ticket()
    context.user_data["section"] = "مشكلة سحب أموال"
    text = (
        f"عزيزي المستخدم،\n"
        f"رقم الشكوى: {ticket}\n\n"
        "بخصوص مشكلة سحب الأموال، يرجى إرسال المعلومات التالية بدقة للمتابعة:\n"
        "1. رقم الحساب (ID الخاص بحسابك)\n"
        "2. مبلغ السحب وتاريخ/وقت الطلب\n"
        "3. طريقة السحب المستخدمة\n\n"
        "بعد إرسال البيانات سيتم مراجعة طلبك والرد عليك."
    )
    await update.message.reply_text(text)

async def deposit_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ticket = new_ticket()
    context.user_data["section"] = "مشكلة إيداع"
    text = (
        f"عزيزي المستخدم،\n"
        f"رقم الشكوى: {ticket}\n\n"
        "بخصوص مشكلة الإيداع، يرجى إرسال:\n"
        "1. رقم الحساب (ID)\n"
        "2. مبلغ الإيداع ووقت التحويل\n"
        "3. تفاصيل عملية التحويل"
    )
    await update.message.reply_text(text)

async def email_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ticket = new_ticket()
    context.user_data["section"] = "مشاكل البريد الإلكتروني وربط الحساب"
    text = (
        f"عزيزي المستخدم،\n"
        f"رقم الشكوى: {ticket}\n\n"
        "بخصوص مشاكل البريد الإلكتروني وربط الحساب، يرجى كتابة:\n"
        "1. رقم الحساب (ID)\n"
        "2. شرح المشكلة التي تواجهك مع البريد الإلكتروني"
    )
    await update.message.reply_text(text)

async def other_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    ticket = new_ticket()
    context.user_data["section"] = "مشكلة أخرى"
    text = (
        f"عزيزي المستخدم،\n"
        f"رقم الشكوى: {ticket}\n\n"
        "يرجى كتابة رقم الحساب (ID) وشرح مختصر للمشكلة ليتم تسجيلها."
    )
    await update.message.reply_text(text)

async def reply_user_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    section = context.user_data.get("section", "استفسار عام")
    msg = update.message.text
    text = (
        f"تم استلام بياناتك ضمن قسم ({section}):\n"
        f"«{msg}»\n\n"
        "شكراً لتواصلك، سيتم التحقق من المعلومات والرد في أقرب وقت."
    )
    await update.message.reply_text(text)

if __name__ == "__main__":
    if not TOKEN:
        raise ValueError("BOT_TOKEN environment variable is not set!")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("info", info_cmd))
    app.add_handler(CommandHandler("withdraw", withdraw_cmd))
    app.add_handler(CommandHandler("deposit", deposit_cmd))
    app.add_handler(CommandHandler("email", email_cmd))
    app.add_handler(CommandHandler("other", other_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply_user_text))
    app.run_polling()
