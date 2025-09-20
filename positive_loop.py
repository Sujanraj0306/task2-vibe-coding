#!/usr/bin/env python3
"""
Simple Loop for Positive Message Conversion
Input messages and see them converted to positive/neutral equivalents
"""

from positive_converter import convert_to_positive

def main():
    print("🌟 Positive Message Converter - Simple Loop")
    print("Type 'exit' to stop")
    print("=" * 50)
    
    while True:
        # Get input
        message = input("\n💬 Your message: ")
        
        # Check for exit
        if message.lower() in ['exit', 'quit', 'q']:
            print("👋 Goodbye! Keep spreading positivity!")
            break
        
        # Skip empty messages
        if not message.strip():
            print("⚠️  Please enter a message")
            continue
        
        # Process the message
        try:
            convert_to_positive(message)
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
