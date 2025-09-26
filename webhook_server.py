from flask import Flask, request
import requests

app = Flask(__name__)

TELEGRAM_TOKEN = "8108750395:AAHJG44tZc6Q-zYSG1F-QXy8OvBT4f_xU3o"
CHAT_IDS = ["8143191072", "7528826841", "1322629568"]

def send_telegram(message):
    for chat_id in CHAT_IDS:
        requests.post(
            f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage",
            data={"chat_id": chat_id, "text": message}
        )

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    pair = data.get("symbol")
    signal = data.get("signal")
    timeframe = data.get("timeframe")
    price = data.get("price")
    sl = data.get("sl")
    tp = data.get("tp")
    confidence = data.get("confidence")
    structure = data.get("structure")

    msg = (
        f"📡 TradingView сигнал\n\n"
        f"📊 #{pair} | ⏱ {timeframe}\n"
        f"{'🟢' if signal == 'Buy' else '🔴'} Сигнал: {signal.upper()}\n"
        f"💰 Цена: {price}\n"
        f"🛡️ SL: {sl} | 🎯 TP: {tp}\n"
        f"📈 Структура: {structure}\n"
        f"📊 Вероятность: {confidence}%\n"
        f"📌 Источник: TradingView Webhook"
    )

    send_telegram(msg)
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
