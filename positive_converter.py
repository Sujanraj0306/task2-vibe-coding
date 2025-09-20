#!/usr/bin/env python3
"""
Positive Message Converter
Converts toxic and negative messages into positive/neutral equivalents
while maintaining the same meaning and intent.
"""

import ollama
import json

# The name of the model you have running in Ollama
MODEL_NAME = 'gemma2:9b' 

def convert_to_positive(message: str):
    """
    Converts toxic and negative messages into positive/neutral equivalents
    while preserving the original meaning and intent.

    Args:
        message (str): The input message to convert
    """
    print(f"\n📝 Original Message: '{message}'")
    
    # Enhanced prompt for positive/neutral conversion
    system_prompt = """
    You are a positive message converter. Your task is to transform messages into positive or neutral equivalents.
    
    1. Classify the message sentiment: 'Positive', 'Neutral', 'Negative', or 'Toxic'
    
    2. For 'Toxic' and 'Negative' messages:
       - Convert them to positive or neutral language
       - Keep the SAME MEANING and intent
       - Use constructive, uplifting, and polite words
       - Focus on solutions rather than problems
       - Make it encouraging and helpful
    
    3. For 'Positive' and 'Neutral' messages:
       - Keep them exactly the same
    
    4. Conversion examples:
       - "This is terrible" → "This could be improved"
       - "I hate this" → "I prefer something different"
       - "You're stupid" → "Let's work together to find a better approach"
       - "This sucks" → "This has room for improvement"
    
    5. Always respond in this JSON format:
    {
      "classification": "...",
      "filtered_message": "...",
      "conversion_type": "positive" or "neutral" or "unchanged"
    }
    
    Do not include any other text or explanations.
    """

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': message},
            ],
            format='json', 
        )

        analysis = json.loads(response['message']['content'])
        
        classification = analysis.get("classification", "Unknown")
        filtered_message = analysis.get("filtered_message", "Error processing message.")
        conversion_type = analysis.get("conversion_type", "unknown")

        # Display results with appropriate emoji
        if classification in ['Toxic', 'Negative']:
            print(f"🔄 Classification: {classification}")
            print(f"✨ Converted to: {conversion_type}")
            print(f"💬 Positive Message: {filtered_message}")
        else:
            print(f"✅ Classification: {classification}")
            print(f"📝 Message: {filtered_message}")

    except json.JSONDecodeError:
        print("❌ Error: The model did not return valid JSON.")
        print(f"Raw output: {response['message']['content']}")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please ensure Ollama is running and the model is available.")


def main():
    """Main function with examples"""
    print("🌟 Positive Message Converter")
    print("=" * 50)
    print("Converting toxic/negative messages to positive/neutral equivalents")
    print("-" * 50)
    
    # Test examples
    test_messages = [
        # Toxic messages
        "You are a complete idiot!",
        "This is the worst thing ever!",
        "I hate everything about this!",
        
        # Negative messages  
        "This is disappointing and bad.",
        "I don't like this at all.",
        "This is not good enough.",
        
        # Positive messages (should stay same)
        "I love this amazing product!",
        "This is wonderful and great!",
        
        # Neutral messages (should stay same)
        "The weather is okay today.",
        "This is fine, nothing special."
    ]
    
    for message in test_messages:
        convert_to_positive(message)
        print("-" * 50)


if __name__ == "__main__":
    main()
