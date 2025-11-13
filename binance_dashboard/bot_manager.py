import os, threading, importlib.util, sqlite3

class BotManager:
    def __init__(self, bot_folder):
        self.bot_folder = bot_folder
        self.bots = {}
        self.threads = {}
        self.db = 'trades.db'
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db)
        conn.execute("""CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY,
            bot TEXT,
            symbol TEXT,
            side TEXT,
            price REAL,
            profit_eur REAL,
            timestamp TEXT
        )""")
        conn.close()

    def load_bot(self, name):
        path = os.path.join(self.bot_folder, f"{name}.py")
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.Bot()

    def start_bot(self, name):
        if name in self.threads:
            return
        bot = self.load_bot(name)
        thread = threading.Thread(target=bot.run)
        thread.start()
        self.bots[name] = bot
        self.threads[name] = thread

    def stop_bot(self, name):
        self.bots[name].stop()
        del self.bots[name]
        del self.threads[name]

    def get_bot_status(self):
        bots = {}
        for f in os.listdir(self.bot_folder):
            if f.endswith('.py'):
                name = f[:-3]
                bots[name] = self.bots[name].status() if name in self.bots else "Stopped"
        return bots

    def get_trade_history(self):
        conn = sqlite3.connect(self.db)
        rows = conn.execute("SELECT * FROM trades ORDER BY timestamp DESC").fetchall()
        conn.close()
        return rows
