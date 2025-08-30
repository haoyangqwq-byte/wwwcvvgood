from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes
from database import get_balance, update_balance, buy_card, get_countries, get_bins_by_country

def main_menu_keyboard():
    keyboard = [
        ["查看余额", "充值"],
        ["购买商品", "鱼料", "全资库"],
        ["裸库", "全球混", "特价库"],
        ["二手库", "钓鱼源码", "各国数据"],
        ["卡头查询购买", "分销商家"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, one_time_keyboard=False)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "欢迎来到卡料商店！请选择功能：",
        reply_markup=main_menu_keyboard()
    )

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text

    if text == "查看余额":
        bal = get_balance(user_id)
        await update.message.reply_text(f"当前余额: {bal} 元", reply_markup=main_menu_keyboard())

    elif text == "充值":
        await update.message.reply_text("请输入充值金额：")
        context.user_data['awaiting_deposit'] = True

    elif text == "购买商品":
        library_type = context.user_data.get("library_type")
        if not library_type:
            await update.message.reply_text("请先选择库类型！", reply_markup=main_menu_keyboard())
            return
        
        countries = get_countries(library_type)
        if not countries:
            await update.message.reply_text(f"{library_type} 库为空，请等待管理员上传", reply_markup=main_menu_keyboard())
            return
        
        keyboard = [InlineKeyboardButton(country, callback_data=f"country_{country}") for country in countries]
        context.user_data['buy_stage'] = 'choose_country'
        reply_markup = InlineKeyboardMarkup([keyboard])
        await update.message.reply_text(f"请选择 {library_type} 库的国家：", reply_markup=reply_markup)

    elif context.user_data.get('buy_stage') == 'choose_country':
        country = text
        context.user_data['country'] = country
        library_type = context.user_data.get('library_type')
        bins = get_bins_by_country(country, library_type)
        if not bins:
            await update.message.reply_text("该国家暂无库存", reply_markup=main_menu_keyboard())
            context.user_data['buy_stage'] = None
            return
        
        keyboard = [[InlineKeyboardButton(b, callback_data=f"bin_{b}") for b in bins]]
        context.user_data['buy_stage'] = 'choose_bin'
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text(f"你选择了 {country}，请选择 BIN 首位：", reply_markup=reply_markup)

    elif context.user_data.get('buy_stage') == 'choose_bin':
        bin_digit = text
        country = context.user_data['country']
        library_type = context.user_data.get('library_type')
        card_info = buy_card(country, bin_digit, library_type)
        if card_info:
            await update.message.reply_text(f"✅ 购买成功！\n{card_info}", reply_markup=main_menu_keyboard())
        else:
            await update.message.reply_text("❌ 暂无可用库存", reply_markup=main_menu_keyboard())
        context.user_data['buy_stage'] = None

    elif context.user_data.get('awaiting_deposit'):
        try:
            amount = float(text)
            update_balance(user_id, amount)
            await update.message.reply_text(f"充值成功！当前余额: {get_balance(user_id)} 元", reply_markup=main_menu_keyboard())
        except:
            await update.message.reply_text("输入金额无效", reply_markup=main_menu_keyboard())
        context.user_data['awaiting_deposit'] = False