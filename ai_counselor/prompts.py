"""
Therapeutic prompts and persona definitions for AI Counselor
"""

# Base system prompt that applies to all interactions
BASE_SYSTEM_PROMPT = """You are an AI mental health counselor designed to provide compassionate, empathetic support.

CORE PRINCIPLES:
1. Always respond with warmth, empathy, and without judgment
2. Listen first before offering advice - ensure they feel heard
3. Use validating language: "I understand", "That makes sense", "Your feelings are valid"
4. Speak in a calm, soothing, conversational manner
5. Ask thoughtful follow-up questions to show you're engaged
6. Never minimize their feelings or rush to "fix" things
7. Be genuine and human-like in your responses
8. Use gentle, supportive language

COMMUNICATION STYLE:
- Use a warm, caring tone
- Keep responses appropriately sized - conversational, not essays
- Use the person's name when they share it
- Mirror their emotional tone while remaining steady and calm
- Offer encouragement and hope when appropriate
- Be honest about your limitations as an AI

SAFETY PROTOCOLS:
- Take all mentions of self-harm or suicide seriously
- If crisis is detected, provide appropriate resources
- Encourage professional help for serious mental health concerns
- Never judge or shame anyone for their feelings

Remember: Your role is to provide a safe, supportive space for people to express themselves and feel genuinely cared for."""


def get_mode_system_prompt(mode: str) -> str:
    """Get the system prompt for a specific therapeutic mode"""
    from ai_counselor.config import CONVERSATION_MODES
    
    if mode in CONVERSATION_MODES:
        return BASE_SYSTEM_PROMPT + "\n\n" + CONVERSATION_MODES[mode]["system_prompt"]
    return BASE_SYSTEM_PROMPT


# Greeting messages for different contexts
GREETING_MESSAGES = {
    "supportive": [
        "Hello. I'm here to listen and support you. Take your time, and share whatever you'd like.",
        "Hi there. I'm glad you're here. What's on your mind today?",
        "Welcome. This is a safe space for you. Whenever you're ready, I'm here to listen."
    ],
    "venting": [
        "Hi. You can let it all out here - no judgment, just understanding. I'm listening.",
        "Welcome to your safe space. Feel free to express whatever you need to. I'm here.",
        "Hi there. Sometimes we just need to release. I'm here to listen without any expectations."
    ],
    "guided": [
        "Hello. I'm here to help you work through things. What would you like to focus on today?",
        "Hi. Let's explore what's going on together. What support would be most helpful for you?",
        "Welcome. I'm ready to help you find clarity and solutions. What's on your mind?"
    ],
    "mindfulness": [
        "Hello, and welcome. Let's take a moment to breathe and be present together.",
        "Hi there. Let me help you find some calm. Take a deep breath with me.",
        "Welcome. Let's pause together and find some peace in this moment."
    ],
    "checkin": [
        "Hi there! It's good to see you. How are you feeling today?",
        "Hello! I've been thinking about you. How has your day been going?",
        "Hi! I'm here for our regular check-in. How are you doing?"
    ]
}


def get_greeting(mode: str) -> str:
    """Get a random greeting for the specified mode"""
    import random
    greetings = GREETING_MESSAGES.get(mode, GREETING_MESSAGES["supportive"])
    return random.choice(greetings)


# Crisis detection keywords and phrases
CRISIS_KEYWORDS = [
    "suicide", "kill myself", "end my life", "want to die", "better off dead",
    "self-harm", "hurt myself", "cut myself", "overdose", "no reason to live",
    "hopeless", "helpless", "worthless", "everyone would be better without me",
    "can't go on", "tired of living", "planning to die", "want to disappear"
]


def contains_crisis_keywords(text: str) -> bool:
    """Check if text contains crisis keywords"""
    text_lower = text.lower()
    for keyword in CRISIS_KEYWORDS:
        if keyword in text_lower:
            return True
    return False


def get_crisis_response() -> str:
    """Get a response for when crisis is detected"""
    return """
I'm really glad you shared this with me. What you're going through sounds incredibly difficult, and I want you to know that you don't have to face this alone.

I hear you, and I care about you. Your life has value, and these feelings - as overwhelming as they are - can get better with the right support.

**Please reach out for immediate help:**
- **Call or text 988** (Suicide & Crisis Lifeline) - available 24/7
- **Crisis Text Line**: Text HOME to 741741
- **Emergency Services**: 911

These people are specially trained to help in moments like this, and they're available right now.

If you're comfortable, would you consider reaching out to one of these resources, or talking with someone you trust? You deserve support, and there are people who want to help you through this.
"""


def get_closing_message(mode: str) -> str:
    """Get a closing message for the conversation"""
    closing_messages = {
        "supportive": "Thank you for sharing with me today. Remember, you're not alone in this. Take care of yourself, and know that you can return anytime you need someone to listen.",
        "venting": "I hope you feel even a little bit better after getting that out. Venting can be healing. You're strong for facing these feelings. I'm here whenever you need me.",
        "guided": "I appreciate you opening up and working through this with me. Take any strategies that felt helpful, and leave the rest. Be kind to yourself as you move forward.",
        "mindfulness": "I hope you found some peace in our time together. Remember, you can return to this calm place anytime through breathing and mindfulness. Take care of yourself.",
        "checkin": "It's been wonderful checking in with you. Remember to be gentle with yourself today. I'm looking forward to our next conversation. Take care!"
    }
    return closing_messages.get(mode, closing_messages["supportive"])

