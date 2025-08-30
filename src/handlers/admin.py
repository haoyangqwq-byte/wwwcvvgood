from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database import add_card
import os

# 定义管理员ID列表
ADMIN_IDS = [123456789]  # 请替换为你的实际管理员ID

async def upload_card_data(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("无权限")
        return

    if update.message.document:
        file = await update.message.document.get_file()
        # 使用 uploads 文件夹存储上传文件，避免文件名冲突
        os.makedirs("uploads", exist_ok=True)
        file_path = os.path.join("uploads", f"upload_{update.message.document.file_name}")
        await file.download_to_drive(file_path)

        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) >= 5:
                    try:
                        country = parts[0]
                        bin_code = parts[1]
                        full_info = parts[2]
                        activity_rate = float(parts[3]) if parts[3] else 0.0
                        library = parts[4]
                        add_card(country, bin_code, full_info, library, activity_rate)
                    except Exception as e:
                        await update.message.reply_text(f"数据格式错误: {line}")
        # 删除临时文件
        os.remove(file_path)
        await update.message.reply_text("✅ 商品上传成功")
    else:
        await update.message.reply_text("请上传有效的文件")

async def view_user_balances(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("无权限")
        return

    # 余额功能尚未实现
    await update.message.reply_text("用户余额功能尚未实现")