def init_db():
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS cards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        country TEXT,
        bin TEXT,
        full_info TEXT,
        sold INTEGER DEFAULT 0,
        activity_rate REAL DEFAULT 0.0,
        library TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        balance REAL DEFAULT 0.0
    )""")
    conn.commit()
    conn.close()

def add_card(country, bin_code, full_info, library, activity_rate):
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("""
    INSERT INTO cards (country, bin, full_info, library, activity_rate) 
    VALUES (?, ?, ?, ?, ?)""", 
    (country, bin_code, full_info, library, activity_rate))
    conn.commit()
    conn.close()

def get_balance(user_id):
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("SELECT balance FROM users WHERE id=?", (user_id,))
    balance = c.fetchone()
    conn.close()
    return balance[0] if balance else 0.0

def update_balance(user_id, amount):
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("INSERT OR IGNORE INTO users (id) VALUES (?)", (user_id,))
    c.execute("UPDATE users SET balance = balance + ? WHERE id=?", (amount, user_id))
    conn.commit()
    conn.close()

def get_countries(library):
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("SELECT DISTINCT country FROM cards WHERE sold=0 AND library=?", (library,))
    countries = [row[0] for row in c.fetchall()]
    conn.close()
    return countries

def get_bins_by_country(country, library):
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("SELECT DISTINCT substr(bin,1,1) FROM cards WHERE country=? AND sold=0 AND library=?",
              (country, library))
    bins = [row[0] for row in c.fetchall()]
    conn.close()
    return bins

def buy_card(country, bin_digit, library):
    conn = sqlite3.connect("cards.db")
    c = conn.cursor()
    c.execute("SELECT id, full_info FROM cards WHERE country=? AND substr(bin,1,1)=? AND sold=0 AND library=? LIMIT 1",
              (country, bin_digit, library))
    row = c.fetchone()
    if row:
        c.execute("UPDATE cards SET sold=1 WHERE id=?", (row[0],))
        conn.commit()
        conn.close()
        return row[1]
    conn.close()
    return None