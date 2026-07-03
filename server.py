import os
from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = os.environ.get('BOT_TOKEN')
CHAT_ID = os.environ.get('CHAT_ID')

@app.route('/')
def home():
    return "CCTV Telegram Bridge is Running!"

@app.route('/webhook', methods=['POST'])
def webhook():
    try:
        if 'file' not in request.files:
            return {"error": "No file"}, 400
        
        file = request.files['file']
        url = f"https://api.telegram.org/bot{TOKEN}/sendVideo"
        files = {'video': (file.filename, file.stream, file.mimetype)}
        data = {'chat_id': CHAT_ID}
        
        response = requests.post(url, files=files, data=data)
        return {"status": "ok"}, 200
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
