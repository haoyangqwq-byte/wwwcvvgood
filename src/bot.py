from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, CallbackQueryHandler
from config import TOKEN
from database import init_db
from handlers.user import start, message_handler
from handlers.admin import select_library, upload

async def main_menu_keyboard():
    keyboard = [
        ["查看余额", "充值"],
        ["购买商品", "鱼料", "全资库"],
        ["裸库", "全球混", "特价库"],
        ["二手库", "钓鱼源码", "各国数据"],
        ["卡头查询购买", "分销商家"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    app.add_handler(CommandHandler("select_library", select_library))
    app.add_handler(MessageHandler(filters.Document.ALL, upload))
    
    init_db()
    print("Bot 已启动...")
    app.run_polling()

if __name__ == "__main__":
    main()