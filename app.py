from flask import Flask, render_template, request, jsonify
import database as db
from ai_engine import VoiceBotEngine
import os

app = Flask(__name__)

bot = VoiceBotEngine()
db.init_db()

@app.route('/')
def home():
    # Load recent history for the UI (keeping UI snappy)
    history = db.get_chat_history(limit=50)
    return render_template('index.html', history=history)

# ROUTE 1: Browser sends audio blob -> We save & transcribe
@app.route('/listen', methods=['POST'])
def listen():
    if 'audio_data' not in request.files:
        return jsonify({"status": "error", "message": "No audio file provided"})

    audio_file = request.files['audio_data']
    temp_path = "temp_upload.wav"
    audio_file.save(temp_path)

    try:
        # Transcribe the uploaded file
        text = bot.transcribe_file(temp_path)
        
        # Cleanup
        if os.path.exists(temp_path):
            os.remove(temp_path)

        if not text:
            return jsonify({"status": "error", "message": "No speech detected."})
        
        return jsonify({"status": "success", "transcribed_text": text})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

# ROUTE 2: User Confirms -> We Generate Response using FULL HISTORY
@app.route('/confirm_and_send', methods=['POST'])
def confirm_and_send():
    data = request.json
    confirmed_text = data.get('message')

    if not confirmed_text:
        return jsonify({"status": "error", "message": "Empty message"})

    # 1. Get FULL Chat History
    # Passing limit=None retrieves the entire conversation.
    # Note: If conversation is extremely long, this might hit Llama3's token limit (8k tokens).
    history = db.get_chat_history(limit=None)

    # 2. Save User Message
    db.save_message("user", confirmed_text)

    # 3. Generate AI Response (Passing full history for context)
    ai_response = bot.generate_response(confirmed_text, history)

    # 4. Save AI Msg & Speak
    db.save_message("assistant", ai_response)
    bot.speak(ai_response)

    return jsonify({
        "status": "success",
        "bot_text": ai_response
    })

@app.route('/delete_history', methods=['POST'])
def delete_history():
    db.clear_db()
    return jsonify({"status": "cleared"})

if __name__ == '__main__':
    app.run(debug=True, port=5000)