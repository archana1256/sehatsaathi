# Enhanced translation service with multiple language support
# In production, replace with actual Google Cloud Translate or other translation APIs

# Language detection patterns
LANGUAGE_PATTERNS = {
    'en': ['the', 'and', 'is', 'are', 'have', 'has', 'what', 'how', 'when', 'where', 'why'],
    'hi': ['मैं', 'है', 'हैं', 'क्या', 'कैसे', 'कब', 'कहाँ', 'क्यों', 'मुझे', 'आपको', 'हमें'],
    'es': ['el', 'la', 'es', 'son', 'tener', 'tiene', 'qué', 'cómo', 'cuándo', 'dónde', 'por qué'],
    'fr': ['le', 'la', 'est', 'sont', 'avoir', 'a', 'quoi', 'comment', 'quand', 'où', 'pourquoi'],
    'de': ['der', 'die', 'das', 'ist', 'sind', 'haben', 'hat', 'was', 'wie', 'wann', 'wo', 'warum'],
    'zh': ['的', '是', '有', '什么', '怎么', '什么时候', '哪里', '为什么', '我', '你', '他'],
    'ar': ['ال', 'هو', 'هي', 'هم', 'ما', 'كيف', 'متى', 'أين', 'لماذا', 'أنا', 'أنت'],
    'pt': ['o', 'a', 'é', 'são', 'ter', 'tem', 'o que', 'como', 'quando', 'onde', 'por que'],
    'ja': ['の', 'は', 'が', 'を', 'に', 'で', 'から', 'まで', '何', 'どう', 'いつ', 'どこ'],
    'ko': ['의', '는', '이', '가', '을', '를', '에', '에서', '무엇', '어떻게', '언제', '어디']
}

# Translation dictionaries for common health terms and responses
TRANSLATIONS = {
    'hi': {
        'welcome': 'नमस्ते! मैं SehatSaathi हूँ। लक्षणों, रोकथाम या टीकों के बारे में पूछें।',
        'fever': 'बुखार',
        'headache': 'सिरदर्द',
        'cough': 'खांसी',
        'joint_pain': 'जोड़ों में दर्द',
        'rash': 'दाने',
        'dengue_symptoms': 'डेंगू के आम लक्षण: तेज बुखार, तेज सिरदर्द, आंखों के पीछे दर्द, जोड़ों/मांसपेशियों में दर्द, दाने।',
        'prevention_tips': 'रोकथाम के टिप्स: हाथ धोएं, मच्छरदानी का उपयोग करें, साफ पानी पीएं।',
        'vaccination': 'टीकाकरण',
        'hospital': 'अस्पताल',
        'doctor': 'डॉक्टर',
        'sorry_not_understood': 'माफ़ करें, मैं समझ नहीं पाया। कृपया दोबारा कहें।'
    },
    'es': {
        'welcome': '¡Hola! Soy SehatSaathi. Pregunta sobre síntomas, prevención o vacunas.',
        'fever': 'fiebre',
        'headache': 'dolor de cabeza',
        'cough': 'tos',
        'joint_pain': 'dolor en las articulaciones',
        'rash': 'erupción',
        'dengue_symptoms': 'Síntomas comunes del dengue: fiebre alta, dolor de cabeza severo, dolor detrás de los ojos, dolor en articulaciones/músculos, erupción.',
        'prevention_tips': 'Consejos de prevención: lavarse las manos, usar mosquiteros, beber agua limpia.',
        'vaccination': 'vacunación',
        'hospital': 'hospital',
        'doctor': 'médico',
        'sorry_not_understood': 'Lo siento, no entiendo. Por favor reformula.'
    },
    'fr': {
        'welcome': 'Bonjour! Je suis SehatSaathi. Demandez-moi des symptômes, de la prévention ou des vaccins.',
        'fever': 'fièvre',
        'headache': 'mal de tête',
        'cough': 'toux',
        'joint_pain': 'douleur articulaire',
        'rash': 'éruption',
        'dengue_symptoms': 'Symptômes courants de la dengue: forte fièvre, mal de tête sévère, douleur derrière les yeux, douleur articulaire/musculaire, éruption.',
        'prevention_tips': 'Conseils de prévention: se laver les mains, utiliser des moustiquaires, boire de l\'eau propre.',
        'vaccination': 'vaccination',
        'hospital': 'hôpital',
        'doctor': 'médecin',
        'sorry_not_understood': 'Désolé, je ne comprends pas. Veuillez reformuler.'
    },
    'de': {
        'welcome': 'Hallo! Ich bin SehatSaathi. Fragen Sie nach Symptomen, Prävention oder Impfungen.',
        'fever': 'Fieber',
        'headache': 'Kopfschmerzen',
        'cough': 'Husten',
        'joint_pain': 'Gelenkschmerzen',
        'rash': 'Ausschlag',
        'dengue_symptoms': 'Häufige Dengue-Symptome: hohes Fieber, starke Kopfschmerzen, Schmerzen hinter den Augen, Gelenk-/Muskelschmerzen, Ausschlag.',
        'prevention_tips': 'Präventionstipps: Hände waschen, Moskitonetze verwenden, sauberes Wasser trinken.',
        'vaccination': 'Impfung',
        'hospital': 'Krankenhaus',
        'doctor': 'Arzt',
        'sorry_not_understood': 'Entschuldigung, ich verstehe nicht. Bitte umformulieren.'
    },
    'zh': {
        'welcome': '你好！我是SehatSaathi。询问症状、预防或疫苗。',
        'fever': '发烧',
        'headache': '头痛',
        'cough': '咳嗽',
        'joint_pain': '关节痛',
        'rash': '皮疹',
        'dengue_symptoms': '登革热常见症状：高烧、严重头痛、眼后疼痛、关节/肌肉疼痛、皮疹。',
        'prevention_tips': '预防提示：洗手、使用蚊帐、饮用清洁水。',
        'vaccination': '疫苗接种',
        'hospital': '医院',
        'doctor': '医生',
        'sorry_not_understood': '抱歉，我不明白。请重新表述。'
    },
    'ar': {
        'welcome': 'مرحباً! أنا SehatSaathi. اسأل عن الأعراض أو الوقاية أو اللقاحات.',
        'fever': 'حمى',
        'headache': 'صداع',
        'cough': 'سعال',
        'joint_pain': 'ألم في المفاصل',
        'rash': 'طفح جلدي',
        'dengue_symptoms': 'أعراض حمى الضنك الشائعة: حمى عالية، صداع شديد، ألم خلف العينين، ألم في المفاصل/العضلات، طفح جلدي.',
        'prevention_tips': 'نصائح الوقاية: غسل اليدين، استخدام الناموسيات، شرب الماء النظيف.',
        'vaccination': 'تطعيم',
        'hospital': 'مستشفى',
        'doctor': 'طبيب',
        'sorry_not_understood': 'عذراً، لا أفهم. يرجى إعادة الصياغة.'
    },
    'pt': {
        'welcome': 'Olá! Sou SehatSaathi. Pergunte sobre sintomas, prevenção ou vacinas.',
        'fever': 'febre',
        'headache': 'dor de cabeça',
        'cough': 'tosse',
        'joint_pain': 'dor nas articulações',
        'rash': 'erupção',
        'dengue_symptoms': 'Sintomas comuns da dengue: febre alta, dor de cabeça severa, dor atrás dos olhos, dor nas articulações/músculos, erupção.',
        'prevention_tips': 'Dicas de prevenção: lavar as mãos, usar mosquiteiros, beber água limpa.',
        'vaccination': 'vacinação',
        'hospital': 'hospital',
        'doctor': 'médico',
        'sorry_not_understood': 'Desculpe, não entendo. Por favor reformule.'
    },
    'ja': {
        'welcome': 'こんにちは！私はSehatSaathiです。症状、予防、ワクチンについてお聞きください。',
        'fever': '発熱',
        'headache': '頭痛',
        'cough': '咳',
        'joint_pain': '関節痛',
        'rash': '発疹',
        'dengue_symptoms': 'デング熱の一般的な症状：高熱、激しい頭痛、目の奥の痛み、関節/筋肉痛、発疹。',
        'prevention_tips': '予防のヒント：手洗い、蚊帳の使用、清潔な水を飲む。',
        'vaccination': 'ワクチン接種',
        'hospital': '病院',
        'doctor': '医師',
        'sorry_not_understood': '申し訳ありませんが、理解できません。言い換えてください。'
    },
    'ko': {
        'welcome': '안녕하세요! 저는 SehatSaathi입니다. 증상, 예방 또는 백신에 대해 문의하세요.',
        'fever': '발열',
        'headache': '두통',
        'cough': '기침',
        'joint_pain': '관절통',
        'rash': '발진',
        'dengue_symptoms': '뎅기열의 일반적인 증상: 고열, 심한 두통, 눈 뒤쪽 통증, 관절/근육통, 발진.',
        'prevention_tips': '예방 팁: 손 씻기, 모기장 사용, 깨끗한 물 마시기.',
        'vaccination': '예방접종',
        'hospital': '병원',
        'doctor': '의사',
        'sorry_not_understood': '죄송합니다. 이해하지 못했습니다. 다시 말씀해 주세요.'
    }
}

def detect_language(text):
    """Detect the language of the input text based on common words"""
    text_lower = text.lower()
    scores = {}
    
    for lang, patterns in LANGUAGE_PATTERNS.items():
        score = sum(1 for pattern in patterns if pattern in text_lower)
        scores[lang] = score
    
    # Return the language with the highest score, default to English
    detected_lang = max(scores, key=scores.get) if max(scores.values()) > 0 else 'en'
    return detected_lang

def detect_and_translate(text, target_lang='en'):
    """Detect language and translate to target language"""
    detected_lang = detect_language(text)
    
    # If target language is English, return as-is
    if target_lang == 'en':
        return detected_lang, text
    
    # For other languages, we'll use our translation dictionary
    # In a real implementation, you'd use a translation API here
    translated_text = text  # For now, keep original text
    return detected_lang, translated_text

def translate_to_user(text, target_lang):
    """Translate response to user's preferred language"""
    if target_lang == 'en':
        return text
    
    # Get translations for the target language
    lang_translations = TRANSLATIONS.get(target_lang, {})
    
    # Simple keyword-based translation
    translated_text = text
    for key, translation in lang_translations.items():
        if key in text.lower():
            # Replace English terms with translated ones
            translated_text = translated_text.replace(key, translation)
    
    return translated_text

def get_welcome_message(lang='en'):
    """Get welcome message in specified language"""
    if lang == 'en':
        return "Namaste! I am SehatSaathi. Ask about symptoms, prevention or vaccines. (Try: Dengue symptoms)"
    
    lang_translations = TRANSLATIONS.get(lang, {})
    return lang_translations.get('welcome', "Hello! I am SehatSaathi. Ask about symptoms, prevention or vaccines.")

def get_common_health_terms(lang='en'):
    """Get common health terms in specified language"""
    if lang == 'en':
        return {
            'fever': 'fever',
            'headache': 'headache', 
            'cough': 'cough',
            'joint_pain': 'joint pain',
            'rash': 'rash'
        }
    
    lang_translations = TRANSLATIONS.get(lang, {})
    return {
        'fever': lang_translations.get('fever', 'fever'),
        'headache': lang_translations.get('headache', 'headache'),
        'cough': lang_translations.get('cough', 'cough'),
        'joint_pain': lang_translations.get('joint_pain', 'joint pain'),
        'rash': lang_translations.get('rash', 'rash')
    }

# Uncomment and use the real Google Cloud Translate when credentials are set up:
# from google.cloud import translate_v2 as translate
# translate_client = translate.Client()
# 
# def detect_and_translate(text, target_lang='en'):
#     detection = translate_client.detect_language(text)
#     detected_lang = detection['language']
#     translation = translate_client.translate(text, target_language=target_lang)
#     translated_text = translation['translatedText']
#     return detected_lang, translated_text
# 
# def translate_to_user(text, target_lang):
#     translation = translate_client.translate(text, target_language=target_lang)
#     return translation['translatedText']
