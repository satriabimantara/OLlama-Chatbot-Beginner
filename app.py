from flask import Flask, render_template, request, jsonify
import requests 

app = Flask(__name__)

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-coder"

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/chat', methods=["POST"])
def chat():
    user_input = request.json.get('message')
    payload = {
        'model':MODEL_NAME,
        'prompt': user_input,
        'temperature': 0.7,  # Sedikit kreativitas untuk jawaban yang natural
        'max_tokens': 500,    # Batasi panjang output
        'stream': False       # Untuk demonstrasi, kita ambil jawaban penuh
    }
    response = requests.post(OLLAMA_API_URL, json=payload)
    data = response.json()
    return jsonify({
        "response": data.get("response", "Sorry, I didn't understand yet")
    })

if __name__ == "__main__":
    app.run(debug=True)