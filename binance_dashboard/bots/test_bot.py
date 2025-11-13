import time, random, sqlite3
from datetime import datetime

class Bot:
    def __init__(self):
        self.running = False
        self.db = 'trades.db'
        self.name = 'test_bot'

    def run(self):
        self.running = True
        while self.running:
            side = random.choice(['BUY', 'SELL'])
            price = round(random.uniform(10000, 30000), 2)
            profit_eur = round(random.uniform(1, 5) * random.choice([-1, 1]), 2)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            conn = sqlite3.connect(self.db)
            conn.execute("INSERT INTO trades (bot, symbol, side, price, profit_eur, timestamp) VALUES (?, ?, ?, ?, ?, ?)",
                         (self.name, 'BTCUSDT', side, price, profit_eur, timestamp))
            conn.commit()
            conn.close()
            print(f"[{timestamp}] {side} {price} → {profit_eur} EUR")
            time.sleep(5)

    def stop(self):
        self.running = False

    def status(self):
        return "Running" if self.running else "Stopped"
