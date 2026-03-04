import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PATHS = {
    'model': os.path.join(BASE_DIR, 'svc.pkl'),
    'symptoms': os.path.join(BASE_DIR, 'dataset', 'symtoms_df.csv'),
    'precautions': os.path.join(BASE_DIR, 'dataset', 'precautions_df.csv'),
    'workout': os.path.join(BASE_DIR, 'dataset', 'workout_df.csv'),
    'medications': os.path.join(BASE_DIR, 'dataset', 'medications.csv'),
    'diets': os.path.join(BASE_DIR, 'dataset', 'diets.csv'),
    'description': os.path.join(BASE_DIR, 'dataset', 'description.csv'),
    'training': os.path.join(BASE_DIR, 'dataset', 'Training.csv'),
    'severity': os.path.join(BASE_DIR, 'dataset', 'Symptom-severity.csv')
}

COLORS = {
    'primary': '#2E86AB',
    'secondary': '#06A77D',
    'accent': '#D62246',
    'warning': '#F77F00',
    'success': '#06A77D',
    'background': '#F0F4F8',
    'card_bg': 'rgba(255, 255, 255, 0.85)',
    'text_dark': '#1A1A2E',
    'text_light': '#6B7280',
    'gradient_start': '#667eea',
    'gradient_end': '#764ba2'
}

RISK_THRESHOLDS = {
    'low': 0.3,
    'medium': 0.6,
    'high': 0.6
}

CONFIDENCE_THRESHOLDS = {
    'high': 0.7,
    'medium': 0.4,
    'low': 0.4
}

EMERGENCY_SYMPTOMS = [
    'chest_pain', 'breathlessness', 'severe_headache', 
    'unconsciousness', 'seizures', 'paralysis',
    'sudden_vision_loss', 'severe_bleeding', 'stroke'
]

UI_CONFIG = {
    'page_title': 'Medical Symptom Analyzer',
    'page_icon': '🏥',
    'layout': 'wide',
    'sidebar_state': 'expanded',
    'max_symptoms': 10,
    'top_predictions': 3,
    'chart_height': 400
}

PAGES = {
    'home': '🏠 Home',
    'diagnosis': '🔍 Symptom Checker',
    'history': '📊 History',
    'encyclopedia': '📚 Disease Encyclopedia',
    'about': 'ℹ️ About'
}

DISCLAIMER = """
**⚠️ Medical Disclaimer**: This tool is for educational and informational purposes only. 
It is NOT a substitute for professional medical advice, diagnosis, or treatment. 
Always seek the advice of your physician or other qualified health provider with any 
questions you may have regarding a medical condition. Never disregard professional 
medical advice or delay in seeking it because of something you have read on this application.
"""

EMERGENCY_NOTICE = """
**🚨 EMERGENCY ALERT**: Based on your symptoms, you may require immediate medical attention. 
Please call emergency services (911/108) or visit the nearest emergency room immediately.
"""
