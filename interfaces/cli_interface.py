"""
Command Line Interface for AI Counselor
"""
import sys
import time
import colorama
from colorama import Fore, Style
from ai_counselor.counselor import AICounselor, create_counselor
from ai_counselor.config import CONVERSATION_MODES


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    
    @staticmethod
    def support(text):
        return f"{Fore.CYAN}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def counselor(text):
        return f"{Fore.GREEN}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def user(text):
        return f"{Fore.BLUE}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def warning(text):
        return f"{Fore.YELLOW}{text}{Style.RESET_ALL}"
    
    @staticmethod
    def error(text):
        return f"{Fore.RED}{text}{Style.RESET_ALL}"


def slow_print(text, delay=0.03):
    """Print text slowly for dramatic effect"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def print_banner():
    """Print the welcome banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║    🤍   AI COUNSELOR - Mental Health Support   🤍                ║
║                                                                   ║
║    A safe space to talk, heal, and find peace                    ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
"""
    print(Fore.MAGENTA + banner + Style.RESET_ALL)


def print_menu():
    """Print the main menu"""
    menu = """
┌─────────────────────────────────────────────────────────────────┐
│                    Available Options                            │
├─────────────────────────────────────────────────────────────────┤
│  /help     - Show this help message                             │
│  /modes    - Show available conversation modes                  │
│  /mode X   - Change to mode X (e.g., /mode venting)             │
│  /clear    - Start a fresh conversation                         │
│  /summary  - Show conversation summary                          │
│  /save     - Save conversation to file                          │
│  /crisis   - Show crisis resources                              │
│  /quit     - End conversation and exit                          │
└─────────────────────────────────────────────────────────────────┘
"""
    print(Colors.support(menu))


def print_modes():
    """Print available conversation modes"""
    print("\n" + "=" * 60)
    print("💚 Available Conversation Modes:")
    print("=" * 60)
    
    for mode, info in CONVERSATION_MODES.items():
        print(f"\n  🌿 {info['name'].upper()}")
        print(f"     {info['description']}")
    
    print("\n" + "=" * 60)


def type_message(message, is_counselor=True):
    """Display a message with typing effect"""
    if is_counselor:
        print("\n" + Colors.counselor("💚 Counselor:"))
    else:
        print("\n" + Colors.user("👤 You:"))
    
    # Print message with typing effect
    for line in message.strip().split('\n'):
        slow_print("  " + line, delay=0.02)
        time.sleep(0.1)


def run_cli():
    """Run the CLI interface"""
    colorama.init()
    
    print_banner()
    print("\nInitializing your personal AI Counselor...")
    print("This is a safe, confidential space. 🤍\n")
    
    # Create counselor instance
    counselor = create_counselor(mode="supportive")
    
    # Show initial greeting
    print_modes()
    print_menu()
    
    # Get initial greeting from counselor
    greeting = counselor.greet()
    type_message(greeting, is_counselor=True)
    
    print("\n" + "-" * 60)
    print(Colors.warning("Type /help for options, or just share what's on your mind..."))
    print("-" * 60)
    
    while True:
        try:
            # Get user input
            user_input = input("\n" + Colors.user("👤 You: ")).strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.startswith('/'):
                command = user_input.lower().split()[0]
                args = user_input.split()[1:] if len(user_input.split()) > 1 else []
                
                if command == '/quit' or command == '/exit':
                    closing = counselor.end_session()
                    type_message(closing, is_counselor=True)
                    print("\n" + Colors.support("Thank you for sharing with me today. Take care of yourself. 🤍"))
                    break
                
                elif command == '/help':
                    print_menu()
                
                elif command == '/modes':
                    print_modes()
                
                elif command == '/mode' and args:
                    new_mode = args[0].lower()
                    if new_mode in CONVERSATION_MODES:
                        counselor.change_mode(new_mode)
                        mode_name = CONVERSATION_MODES[new_mode]['name']
                        type_message(f"Switched to {mode_name} mode. How can I support you?", is_counselor=True)
                    else:
                        print(Colors.error(f"Unknown mode: {new_mode}. Available modes: {', '.join(CONVERSATION_MODES.keys())}"))
                
                elif command == '/clear':
                    counselor.clear_conversation()
                    print(Colors.support("Conversation cleared. Starting fresh. 💚"))
                    greeting = counselor.greet()
                    type_message(greeting, is_counselor=True)
                
                elif command == '/summary':
                    summary = counselor.get_conversation_summary()
                    print("\n" + Colors.support("📊 Conversation Summary:"))
                    print(summary)
                
                elif command == '/save':
                    filepath = counselor.save_conversation()
                    print(Colors.support(f"Conversation saved to: {filepath}"))
                
                elif command == '/crisis':
                    resources = counselor.get_crisis_resources()
                    print("\n" + Colors.warning("📞 Crisis Resources:"))
                    for resource, value in resources.items():
                        print(f"  • {resource.replace('_', ' ').title()}: {value}")
                
                else:
                    print(Colors.warning(f"Unknown command: {command}. Type /help for available commands."))
            
            else:
                # Regular message - get counselor response
                print(Colors.support("\n💭 Thinking..."))
                response = counselor.chat(user_input)
                
                # Display response
                type_message(response, is_counselor=True)
                
                # If crisis was detected, show additional info
                if counselor.crisis_detected:
                    print("\n" + Colors.warning("⚠️ Crisis mode activated. Resources have been provided above."))
        
        except KeyboardInterrupt:
            print("\n\n" + Colors.support("Session interrupted. Type /quit to exit properly, or your conversation will be saved."))
        
        except Exception as e:
            print(Colors.error(f"\nAn error occurred: {str(e)}"))
            print("Please try again or type /quit to exit.")


if __name__ == "__main__":
    run_cli()

