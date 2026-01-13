# 🤍 AI Counselor - Mental Health Support AI

A compassionate, calming AI counselor that provides empathetic support and meaningful conversations for mental health and emotional well-being.

![AI Counselor](https://img.shields.io/badge/AI-Counselor-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![Ollama](https://img.shields.io/badge/Ollama-LLM-orange)

## 🌟 Features

### 💚 Calming Persona
- Warm, empathetic responses that mirror real psychiatrists
- Non-judgmental, active listening approach
- Personalized conversations with memory
- Multiple therapeutic conversation modes

### 🗣️ Multiple Interfaces
- **Web Interface**: Beautiful, browser-based chat with calming design
- **CLI Interface**: Lightweight terminal-based conversations
- **Voice Support**: Optional text-to-speech for voice interactions

### 🎯 Therapeutic Modes
1. **Supportive Listener** - Compassionate presence for when you need to talk
2. **Venting Space** - Safe space to release emotions without judgment
3. **Guided Support** - Practical guidance and coping strategies
4. **Mindfulness Coach** - Guided relaxation and breathing exercises
5. **Daily Check-in** - Gentle mood and wellness check

### 🛡️ Safety Features
- **Crisis Detection**: Automatically identifies crisis keywords
- **Resource Provision**: Provides 988 and other helpline resources
- **Privacy-First**: Local processing, no data sharing
- **Professional Boundaries**: Clear about AI limitations

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- [Ollama](https://ollama.com) installed and running
- At least 2GB RAM available

### Installation

1. **Clone or navigate to the project directory:**
```bash
cd Ai_counsellor
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Copy environment file:**
```bash
cp .env.example .env
```

4. **Make sure Ollama is running with your preferred model:**
```bash
# Pull the model (if not already installed)
ollama pull gemma3:1b  # Recommended for faster responses
# OR
ollama pull gemma3:latest  # More capable but slower
```

### Running the Application

**Option 1: Interactive Menu**
```bash
python main.py
```

**Option 2: Direct CLI Interface**
```bash
python -m interfaces.cli_interface
```

**Option 3: Web Interface**
```bash
python -m interfaces.web_interface
```
Then open http://localhost:8000 in your browser

## 📁 Project Structure

```
Ai_counsellor/
├── ai_counselor/           # Core counseling engine
│   ├── __init__.py
│   ├── counselor.py        # Main AI counselor class
│   ├── config.py           # Configuration settings
│   └── prompts.py          # Therapeutic prompts & personas
├── interfaces/             # User interfaces
│   ├── cli_interface.py    # Command-line interface
│   └── web_interface.py    # FastAPI web interface
│   ├── templates/          # HTML templates
│   └── static/             # CSS & JavaScript files
├── data/                   # Data storage
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## ⚙️ Configuration

Edit the `.env` file to customize settings:

```env
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=gemma3:1b

# Generation Settings
MAX_TOKENS=1024
TEMPERATURE=0.7
CONVERSATION_MEMORY=20

# Web Server Settings
WEB_HOST=0.0.0.0
WEB_PORT=8000

# Therapeutic Settings
DEFAULT_MODE=supportive
CRISIS_DETECTION_ENABLED=true
```

## 💬 Usage Examples

### CLI Interface Commands
```
/help     - Show help message
/modes    - List available conversation modes
/mode X   - Switch to mode X (e.g., /mode venting)
/clear    - Start fresh conversation
/summary  - View conversation summary
/crisis   - Show crisis resources
/quit     - Exit
```

### Supported Models
The application works with any Ollama model. Recommended models:
- **gemma3:1b** - Fast, lightweight, good for quick conversations
- **gemma3:latest** - More capable, slightly slower
- **llama3.2** - Excellent reasoning and empathy
- **mistral** - Balanced performance

## 🎨 Design Principles

### Communication Style
- ✅ Warm, caring tone
- ✅ Validating and non-judgmental
- ✅ Active listening through thoughtful responses
- ✅ Appropriate response lengths
- ✅ Genuine and human-like

### Safety & Ethics
- ⚠️ Clear about AI limitations
- ⚠️ Encourages professional help when needed
- ⚠️ Takes all mental health concerns seriously
- ⚠️ Never replaces emergency services

## 🔧 Troubleshooting

### Ollama not running?
```bash
ollama serve
```

### Model not found?
```bash
ollama pull gemma3:1b
```

### Port already in use?
Change the port in `.env`:
```env
WEB_PORT=8001
```

### Slow responses?
Try the smaller model:
```bash
ollama pull gemma3:1b
```

## 📝 Disclaimer

⚠️ **Important**: This AI Counselor is a supportive tool designed to provide a listening ear and general guidance. It is **NOT** a replacement for:

- Professional mental health treatment
- Medical diagnosis or treatment
- Emergency services
- Crisis intervention from trained professionals

If you're experiencing a mental health crisis, please contact:
- **988** - Suicide & Crisis Lifeline
- **911** - Emergency Services
- **741741** - Crisis Text Line

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Remember: You are not alone. Help is always available. 🤍**

If you or someone you know is struggling, please reach out to the resources above or speak with a trusted person in your life.

