"""
Core AI Counselor Engine using Ollama
"""
import ollama
from typing import List, Dict, Optional
from datetime import datetime
import json
import os
from ai_counselor.config import (
    OLLAMA_BASE_URL, OLLAMA_MODEL, MAX_TOKENS, TEMPERATURE,
    CONVERSATION_MEMORY, CONVERSATION_HISTORY_FILE, CRISIS_RESOURCES,
    CRISIS_DETECTION_ENABLED
)
from ai_counselor.prompts import (
    get_mode_system_prompt, get_greeting, get_crisis_response,
    get_closing_message, contains_crisis_keywords
)


class ConversationManager:
    """Manages conversation history and context"""
    
    def __init__(self, max_memory: int = None, user_id: str = None):
        self.messages: List[Dict] = []
        self.max_memory = max_memory or CONVERSATION_MEMORY
        self.session_start = datetime.now()
        self.user_name = None
        self.user_id = user_id
    
    def add_message(self, role: str, content: str):
        """Add a message to the conversation"""
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        # Keep only recent messages to stay within context window
        if len(self.messages) > self.max_memory:
            self.messages = self.messages[-self.max_memory:]
    
    def get_history(self) -> List[Dict]:
        """Get conversation history for the model"""
        return self.messages.copy()
    
    def clear_history(self):
        """Clear conversation history"""
        self.messages = []
        self.session_start = datetime.now()
    
    def set_user_name(self, name: str):
        """Store user's name for personalization"""
        self.user_name = name
    
    def get_summary(self) -> str:
        """Get a brief summary of the conversation"""
        if not self.messages:
            return "No conversation yet."

        summary = f"Session started: {self.session_start.strftime('%Y-%m-%d %H:%M')}\n"
        summary += f"Messages exchanged: {len(self.messages)}\n"

        # Count user vs assistant messages
        user_msgs = sum(1 for m in self.messages if m["role"] == "user")
        assistant_msgs = sum(1 for m in self.messages if m["role"] == "assistant")

        summary += f"User messages: {user_msgs}\n"
        summary += f"Counselor responses: {assistant_msgs}"

        return summary

    def save_conversation(self):
        """Save conversation to user's file"""
        if not self.user_id:
            return

        from ai_counselor.user_manager import user_manager
        user_dir = user_manager.get_user_data_dir(self.user_id)
        filepath = user_dir / "conversation.json"

        conversation_data = {
            "session_start": self.session_start.isoformat(),
            "messages": self.messages,
            "user_name": self.user_name
        }

        with open(filepath, 'w') as f:
            json.dump(conversation_data, f, indent=2)

    def load_conversation(self):
        """Load conversation from user's file"""
        if not self.user_id:
            return

        from ai_counselor.user_manager import user_manager
        user_dir = user_manager.get_user_data_dir(self.user_id)
        filepath = user_dir / "conversation.json"

        if filepath.exists():
            with open(filepath, 'r') as f:
                data = json.load(f)
                self.messages = data.get("messages", [])
                self.user_name = data.get("user_name")
                # Update session start if loaded
                if "session_start" in data:
                    self.session_start = datetime.fromisoformat(data["session_start"])


class AICounselor:
    """Main AI Counselor class"""
    
    def __init__(self, model: str = None, mode: str = "supportive", user_id: str = None):
        self.model = model or OLLAMA_MODEL
        self.base_url = OLLAMA_BASE_URL
        self.current_mode = mode
        self.conversation = ConversationManager(user_id=user_id)
        self.system_prompt = get_mode_system_prompt(mode)
        self.crisis_detected = False

        print(f"🧠 AI Counselor initialized with model: {self.model}")
        print(f"💚 Mode: {mode}")
    
    def change_mode(self, new_mode: str):
        """Change the therapeutic conversation mode"""
        self.current_mode = new_mode
        self.system_prompt = get_mode_system_prompt(new_mode)
        print(f"Mode changed to: {new_mode}")
    
    def _build_prompt(self, user_message: str) -> List[Dict]:
        """Build the prompt for the Ollama model"""
        messages = [{"role": "system", "content": self.system_prompt}]
        messages.extend(self.conversation.get_history())
        messages.append({"role": "user", "content": user_message})
        return messages
    
    def _check_for_crisis(self, message: str) -> bool:
        """Check if message indicates crisis"""
        if not CRISIS_DETECTION_ENABLED:
            return False
        return contains_crisis_keywords(message)
    
    def chat(self, user_message: str) -> str:
        """Send a message and get counselor's response"""
        # Check for crisis keywords
        if self._check_for_crisis(user_message):
            self.crisis_detected = True
            crisis_response = get_crisis_response()
            self.conversation.add_message("user", user_message)
            self.conversation.add_message("assistant", crisis_response)
            return f"⚠️ {crisis_response}"
        
        # Add user message to conversation
        self.conversation.add_message("user", user_message)
        
        try:
            # Build prompt with conversation history
            messages = self._build_prompt(user_message)
            
            # Call Ollama model
            response = ollama.chat(
                model=self.model,
                messages=messages,
                options={
                    "temperature": TEMPERATURE,
                    "num_predict": MAX_TOKENS,
                }
            )
            
            # Extract assistant's response
            assistant_message = response['message']['content']
            
            # Add to conversation history
            self.conversation.add_message("assistant", assistant_message)
            
            return assistant_message
            
        except Exception as e:
            error_msg = f"I apologize, but I encountered an issue: {str(e)}. Please try again."
            print(f"Error in chat: {e}")
            return error_msg
    
    def greet(self) -> str:
        """Get a greeting message"""
        greeting = get_greeting(self.current_mode)
        self.conversation.add_message("assistant", greeting)
        return greeting
    
    def end_session(self) -> str:
        """End the conversation with a closing message"""
        closing = get_closing_message(self.current_mode)
        self.conversation.add_message("assistant", closing)
        return closing
    
    def get_conversation_summary(self) -> str:
        """Get summary of current conversation"""
        return self.conversation.get_summary()
    
    def save_conversation(self, filename: str = None) -> str:
        """Save conversation to file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.json"
        
        filepath = os.path.join(os.path.dirname(CONVERSATION_HISTORY_FILE), filename)
        
        conversation_data = {
            "session_start": self.conversation.session_start.isoformat(),
            "model": self.model,
            "mode": self.current_mode,
            "messages": self.conversation.get_history(),
            "summary": self.get_conversation_summary()
        }
        
        with open(filepath, 'w') as f:
            json.dump(conversation_data, f, indent=2)
        
        return filepath
    
    def clear_conversation(self):
        """Clear current conversation"""
        self.conversation.clear_history()
        self.crisis_detected = False
    
    def get_available_modes(self) -> Dict[str, str]:
        """Get list of available conversation modes"""
        from ai_counselor.config import CONVERSATION_MODES
        return {mode: info["description"] for mode, info in CONVERSATION_MODES.items()}
    
    def get_crisis_resources(self) -> Dict[str, str]:
        """Get crisis resources"""
        return CRISIS_RESOURCES


def create_counselor(mode: str = "supportive", model: str = None, user_id: str = None) -> AICounselor:
    """Factory function to create a counselor instance"""
    return AICounselor(model=model, mode=mode, user_id=user_id)

