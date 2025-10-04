#!/usr/bin/env python3
"""
Telegram Bot with Persian Greeting Support
"""
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Persian greetings
PERSIAN_GREETINGS = [
    'سلام',
    'درود',
    'صبح بخیر',
    'عصر بخیر',
    'شب بخیر',
    'چطوری',
    'حالت چطوره',
]

PERSIAN_RESPONSES = [
    'سلام! چطور می‌تونم کمکت کنم؟',
    'درود بر شما! خوشحالم که با شما صحبت می‌کنم.',
    'سلام عزیز! امیدوارم حالت خوب باشه.',
]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    await update.message.reply_text(
        f'سلام {user.first_name}! 👋\n'
        'به ربات تلگرام خوش آمدید.\n'
        'می‌توانید به فارسی یا انگلیسی با من صحبت کنید.'
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    await update.message.reply_text(
        'راهنما:\n'
        '/start - شروع مکالمه\n'
        '/help - نمایش این راهنما\n'
        'شما می‌توانید به زبان فارسی با من سلام کنید!'
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle user messages and respond to Persian greetings."""
    message_text = update.message.text.strip()
    
    # Check if message is a Persian greeting
    for greeting in PERSIAN_GREETINGS:
        if greeting in message_text:
            import random
            response = random.choice(PERSIAN_RESPONSES)
            await update.message.reply_text(response)
            return
    
    # Default response for other messages
    await update.message.reply_text(
        'پیام شما دریافت شد. برای شروع، /start را بزنید.'
    )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log errors caused by Updates."""
    logger.error(f'Update {update} caused error {context.error}')


def main() -> None:
    """Start the bot."""
    # Get token from environment variable
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    
    if not token:
        logger.error('TELEGRAM_BOT_TOKEN environment variable not set!')
        print('❌ Error: Please set TELEGRAM_BOT_TOKEN environment variable')
        print('Usage: export TELEGRAM_BOT_TOKEN="your-bot-token-here"')
        return
    
    # Create the Application
    application = Application.builder().token(token).build()
    
    # Register handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Register error handler
    application.add_error_handler(error_handler)
    
    # Start the Bot
    logger.info('Bot is starting... 🚀')
    print('✅ Bot started successfully!')
    print('Press Ctrl+C to stop')
    
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()
