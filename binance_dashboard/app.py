from flask import Flask, render_template, request, redirect
from dotenv import load_dotenv
from bot_manager import BotManager
import os

load_dotenv()
app = Flask(__name__)
manager = BotManager(bot_folder='bots')

@app.route('/')
def index():
    bots = manager.get_bot_status()
    trades = manager.get_trade_history()
    return render_template('index.html', bots=bots, trades=trades)

@app.route('/start_bot', methods=['POST'])
def start_bot():
    manager.start_bot(request.form['bot_name'])
    return redirect('/')

@app.route('/stop_bot', methods=['POST'])
def stop_bot():
    manager.stop_bot(request.form['bot_name'])
    return redirect('/')





if __name__ == '__main__':
    import webbrowser
    import threading
    import time
    import requests

    def open_browser_when_ready():
        for _ in range(20):  # max 10 másodpercig próbálkozunk
            try:
                response = requests.get("http://127.0.0.1:5000")
                if response.status_code == 200:
                    webbrowser.open("http://127.0.0.1:5000")
                    break
            except:
                pass
            time.sleep(0.5)

    threading.Thread(target=open_browser_when_ready).start()
    app.run()
