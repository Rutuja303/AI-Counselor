"""
AI Counselor Package
A mental health support AI powered by Ollama
"""

__version__ = "1.0.0"
__author__ = "AI Counselor Team"

from ai_counselor.counselor import AICounselor, create_counselor, ConversationManager

__all__ = [
    'AICounselor',
    'create_counselor',
    'ConversationManager'
]

