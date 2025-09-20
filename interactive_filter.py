#!/usr/bin/env python3
"""
Interactive version of the LLM-based chat filter
Allows users to input messages and see real-time filtering results
"""

from llm_filter import filter_message_with_llm
import sys

def main():
    """Interactive chat filter interface"""
    print("🤖 LLM-Based Chat Content Moderation")
    print("=" * 40)
    print("Enter messages to analyze and filter.")
    print("Type 'quit', 'exit', or 'q' to stop.")
    print("Type 'help' for more information.")
    print("-" * 40)
    
    while True:
        try:
            # Get user input
            message = input("\n💬 Enter message: ").strip()
            
            # Handle special commands
            if message.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            elif message.lower() == 'help':
                print("\n📖 Help:")
                print("  - Enter any message to analyze its sentiment and filter if needed")
                print("  - The system will classify messages as: Positive, Neutral, Negative, or Toxic")
                print("  - Toxic messages will be automatically rewritten to be polite")
                print("  - Type 'quit', 'exit', or 'q' to stop")
                continue
            elif not message:
                print("⚠️  Please enter a message")
                continue
            
            # Process the message
            filter_message_with_llm(message)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            print("Please try again or check your Ollama setup.")

if __name__ == "__main__":
    main()
