# Telegram Card Bot

This project is a Telegram bot designed for selling credit cards. It allows users to view their balance, purchase cards, and provides admin functionalities for managing card data.

## Project Structure

```
telegram-card-bot
├── src
│   ├── bot.py               # Main entry point for the Telegram bot
│   ├── database.py          # Handles database operations
│   ├── handlers
│   │   ├── user.py          # User interaction handlers
│   │   └── admin.py         # Admin-specific actions
│   └── utils
│       └── __init__.py      # Utility functions
├── requirements.txt          # Project dependencies
├── config.py                 # Configuration settings
├── README.md                 # Project documentation
└── cards.db                  # SQLite database file
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd telegram-card-bot
   ```

2. **Install dependencies:**
   Make sure you have Python installed. Then, run:
   ```
   pip install -r requirements.txt
   ```

3. **Configure the bot:**
   Edit the `config.py` file to include your bot token and admin user IDs.

4. **Run the bot:**
   Execute the following command to start the bot:
   ```
   python src/bot.py
   ```

## Features

- **User Functions:**
  - View balance
  - Purchase credit cards
  - Receive updates and notifications

- **Admin Functions:**
  - Upload card data
  - Manage user balances
  - Monitor transactions

## Database

The bot uses an SQLite database (`cards.db`) to store card information, user balances, and transaction records. The database schema is defined in the `database.py` file.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.