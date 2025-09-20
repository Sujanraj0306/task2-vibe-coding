#!/usr/bin/env python3
"""
Simple Loop-based Chat Filter
Just input messages and see results - exit when done
"""

from llm_filter import filter_message_with_llm

def main():
    print("🤖 Chat Content Moderation - Simple Loop")
    print("Type 'exit' to stop")
    print("-" * 40)
    
    while True:
        # Get input
        message = input("\n💬 Your message: ")
        
        # Check for exit
        if message.lower() in ['exit', 'quit', 'q']:
            print("👋 Goodbye!")
            break
        
        # Skip empty messages
        if not message.strip():
            print("⚠️  Please enter a message")
            continue
        
        # Process the message
        try:
            filter_message_with_llm(message)
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
