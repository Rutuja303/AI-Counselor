"""
AI Counselor - Main Entry Point
A mental health support AI powered by Ollama
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def print_banner():
    """Print welcome banner"""
    banner = """
╔═══════════════════════════════════════════════════════════════════║
║                                                                   ║
║       AI COUNSELOR - Mental Health Support                       ║
║                                                                   ║
║    Your safe space to talk, heal, and find peace                 ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
"""
    print("\033[96m" + banner + "\033[0m")


def print_menu():
    """Print the main menu"""
    menu = """
┌─────────────────────────────────────────────────────────────────┐
│                    Welcome to AI Counselor                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Choose your interface:                                         │
│                                                                 │
│  [1] 🌐  Web Interface (Browser-based)                          │
│       - Beautiful, calming web interface                        │
│       - Easy to use with any browser                            │
│       - Best for extended conversations                         │
│                                                                 │
│  [2] 💻  CLI Interface (Terminal)                               │
│       - Quick and lightweight                                   │
│       - Works in terminal/console                               │
│       - Great for fast conversations                            │
│                                                                 │
│  [3] 🚪  Exit                                                    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
"""
    print(menu)


def main():
    """Main entry point"""
    print_banner()
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\n🌐 Starting Web Interface...")
            print("Press Ctrl+C to stop the server\n")
            from interfaces.web_interface import run_web_server
            try:
                run_web_server()
            except KeyboardInterrupt:
                print("\n\nWeb server stopped. Goodbye! 🤍")
                break
        
        elif choice == '2':
            print("\n💻 Starting CLI Interface...")
            from interfaces.cli_interface import run_cli
            run_cli()
            break
        
        elif choice == '3':
            print("\n👋 Thank you for using AI Counselor. Take care of yourself! 🤍\n")
            break
        
        else:
            print("\n⚠️ Invalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()

