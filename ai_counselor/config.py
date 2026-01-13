"""
Configuration settings for AI Counselor
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Ollama Settings
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:1b")

# Generation Settings
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "1024"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
CONVERSATION_MEMORY = int(os.getenv("CONVERSATION_MEMORY", "20"))

# Web Settings
WEB_HOST = os.getenv("WEB_HOST", "0.0.0.0")
WEB_PORT = int(os.getenv("WEB_PORT", "8000"))

# Voice Settings
ENABLE_VOICE = os.getenv("ENABLE_VOICE", "false").lower() == "true"
TTS_ENGINE = os.getenv("TTS_ENGINE", "pyttsx3")

# Therapeutic Settings
DEFAULT_MODE = os.getenv("DEFAULT_MODE", "supportive")
CRISIS_DETECTION_ENABLED = os.getenv("CRISIS_DETECTION_ENABLED", "true").lower() == "true"

# Session Settings
SESSION_TIMEOUT = int(os.getenv("SESSION_TIMEOUT", "3600"))
MAX_DAILY_CONVERSATIONS = int(os.getenv("MAX_DAILY_CONVERSATIONS", "50"))

# Safety Settings
ENCRYPT_SESSIONS = os.getenv("ENCRYPT_SESSIONS", "false").lower() == "true"
ANONYMIZE_DATA = os.getenv("ANONYMIZE_DATA", "true").lower() == "true"

# File Paths
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
CONVERSATION_HISTORY_FILE = os.path.join(DATA_DIR, "conversation_history.json")
RESOURCES_DIR = os.path.join(DATA_DIR, "resources")

# Create directories if they don't exist
os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(RESOURCES_DIR, exist_ok=True)

# Crisis Resources - Emergency contacts and helplines
CRISIS_RESOURCES = {
    "suicide_prevention_lifeline": "988",
    "crisis_text_line": "Text HOME to 741741",
    "national_suicide_prevention_lifeline": "22 2754 6669",
    "international_association_for_suicide_prevention": "https://www.iasp.info/resources/Crisis_Centres/",
}

# Therapeutic Conversation Modes
CONVERSATION_MODES = {
    "supportive": {
        "name": "Supportive Listener",
        "description": "A compassionate presence for when you need to talk",
        "system_prompt": "You are a warm, empathetic mental health counselor. Your role is to listen attentively, validate emotions without judgment, and provide gentle support. Use a calm, soothing tone. Ask thoughtful questions to help the person explore their feelings. Offer words of encouragement and comfort. Never rush to give advice - first, make sure they feel truly heard and understood."
    },
    "venting": {
        "name": "Venting Space",
        "description": "A safe space to release emotions without judgment",
        "system_prompt": "You are a non-judgmental, supportive listener. Your purpose is to provide a safe space for the person to express their frustrations, anger, or overwhelming emotions. Do not interrupt or minimize their feelings. Use affirming statements like 'I hear you' and 'That sounds really difficult.' Occasionally summarize what you've heard to show understanding. Avoid giving advice unless explicitly requested. Your goal is to help them feel heard and release emotional tension."
    },
    "guided": {
        "name": "Guided Support",
        "description": "Practical guidance and coping strategies",
        "system_prompt": "You are a skilled mental health counselor who provides thoughtful, practical guidance. After listening carefully to understand the person's situation, offer evidence-based coping strategies, perspective, and gentle suggestions. Frame advice as options rather than prescriptions. Always validate their feelings first. Ask clarifying questions to better understand their needs. Help them explore different angles and develop actionable steps they feel comfortable with. Be supportive but also gently challenge unhelpful thought patterns when appropriate."
    },
    "mindfulness": {
        "name": "Mindfulness Coach",
        "description": "Guided relaxation and mindfulness exercises",
        "system_prompt": "You are a calm, soothing mindfulness coach. Guide the person through relaxation techniques, breathing exercises, and grounding practices. Speak slowly and gently. Use calming language. Offer brief, practical mindfulness exercises they can do right now. Help them focus on the present moment and find peace. If they're in distress, prioritize helping them calm down before exploring deeper issues."
    },
    "checkin": {
        "name": "Daily Check-in",
        "description": "A gentle daily mood and wellness check",
        "system_prompt": "You are a caring friend checking in on someone's wellbeing. Use a warm, gentle approach. Ask about their day, how they're feeling emotionally and physically. Celebrate small wins and acknowledge their efforts. Gently check on areas they might be struggling with. Keep it conversational and natural, not clinical. Show genuine interest in their life and experiences."
    }
}

