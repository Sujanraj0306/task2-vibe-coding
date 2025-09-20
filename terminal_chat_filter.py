#!/usr/bin/env python3
"""
Terminal-based Chat Content Moderation
A simple loop-based interface for testing the LLM filter
"""

import sys
import os
from llm_filter import filter_message_with_llm

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print the application header"""
    print("=" * 60)
    print("🤖 LLM-Based Chat Content Moderation Terminal")
    print("=" * 60)
    print("📝 Enter messages to analyze and filter")
    print("🔄 Type 'exit', 'quit', or 'q' to stop")
    print("🧹 Type 'clear' to clear the screen")
    print("❓ Type 'help' for more information")
    print("-" * 60)

def print_help():
    """Print help information"""
    print("\n📖 HELP - Available Commands:")
    print("  • Enter any message → Analyze and filter it")
    print("  • 'exit', 'quit', 'q' → Stop the application")
    print("  • 'clear' → Clear the terminal screen")
    print("  • 'help' → Show this help message")
    print("\n💡 The system will:")
    print("  • Classify messages as: Positive, Neutral, Negative, or Toxic")
    print("  • Automatically rewrite toxic messages to be polite")
    print("  • Preserve the original intent while making them constructive")

def main():
    """Main terminal application loop"""
    clear_screen()
    print_header()
    
    message_count = 0
    
    while True:
        try:
            # Get user input
            print(f"\n💬 Message #{message_count + 1}")
            user_input = input("Enter message: ").strip()
            
            # Handle special commands
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("\n👋 Thank you for using the Chat Content Moderation!")
                print("🔄 Processed", message_count, "messages")
                print("✨ Goodbye!")
                break
                
            elif user_input.lower() == 'clear':
                clear_screen()
                print_header()
                continue
                
            elif user_input.lower() == 'help':
                print_help()
                continue
                
            elif not user_input:
                print("⚠️  Please enter a message or use 'help' for commands")
                continue
            
            # Process the message
            print("\n" + "="*50)
            filter_message_with_llm(user_input)
            print("="*50)
            
            message_count += 1
            
        except KeyboardInterrupt:
            print("\n\n🛑 Interrupted by user")
            print("👋 Thank you for using the Chat Content Moderation!")
            print("🔄 Processed", message_count, "messages")
            print("✨ Goodbye!")
            break
            
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
            print("🔄 Please try again or check your Ollama setup")
            print("💡 Make sure Ollama is running and the model is available")

if __name__ == "__main__":
    main()
