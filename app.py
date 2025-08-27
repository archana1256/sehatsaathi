from flask import Flask, render_template, request, jsonify
from utils import detect_and_translate, translate_to_user, get_welcome_message
from chatbot_logic import get_bot_response

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/test')
def test():
    return "Health Chatbot Server is Running! 🚀"

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_input = data.get('message')
    user_location = data.get('location')  # optional

    detected_lang, translated_text = detect_and_translate(user_input, target_lang='en')
    bot_response_en = get_bot_response(translated_text, user_location=user_location)
    bot_response_user = translate_to_user(bot_response_en, target_lang=detected_lang)

    return jsonify({'response': bot_response_user})

@app.route('/api/chat', methods=['POST'])
def api_chat():
    """API endpoint for the new frontend"""
    data = request.json
    user_input = data.get('message', '')
    user_location = data.get('location', '')  # optional
    user_language = data.get('language', 'en')  # new language parameter

    if not user_input:
        return jsonify({'response': 'Please provide a message.'})

    detected_lang, translated_text = detect_and_translate(user_input, target_lang='en')
    bot_response_en = get_bot_response(translated_text, user_location=user_location)
    bot_response_user = translate_to_user(bot_response_en, target_lang=user_language)

    return jsonify({'response': bot_response_user})

@app.route('/api/languages', methods=['GET'])
def get_languages():
    """API endpoint to get supported languages"""
    languages = {
        'en': 'English',
        'hi': 'हिंदी (Hindi)',
        'es': 'Español (Spanish)',
        'fr': 'Français (French)',
        'de': 'Deutsch (German)',
        'zh': '中文 (Chinese)',
        'ar': 'العربية (Arabic)',
        'pt': 'Português (Portuguese)',
        'ja': '日本語 (Japanese)',
        'ko': '한국어 (Korean)'
    }
    return jsonify(languages)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
