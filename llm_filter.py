import ollama
import json

# The name of the model you have running in Ollama
# Replace this with your model, e.g., "gemma3:12b"
MODEL_NAME = 'gemma2:9b' 

def filter_message_with_llm(message: str):
    """
    Analyzes and filters a chat message using a local LLM via Ollama.

    This function sends the message to a language model with specific instructions
    to classify its sentiment and rewrite it if it's toxic.

    Args:
        message (str): The input chat message from the user.
    """
    print(f"\nOriginal Message: '{message}'")
    
    # 1. We create a detailed "system prompt" to guide the model's behavior.
    # This is crucial for getting reliable, structured output.
    system_prompt = """
    You are an intelligent chat content moderator. Your task is to analyze and transform user messages.
    1. First, classify the message's sentiment into one of four categories: 'Positive', 'Neutral', 'Negative', or 'Toxic'.
    2. For 'Toxic' and 'Negative' messages: Convert them into positive or neutral equivalents that convey the SAME MEANING but use constructive, polite, and uplifting language.
    3. For 'Positive' and 'Neutral' messages: Keep them EXACTLY the same as the original message.
    4. When converting toxic/negative messages, focus on:
       - Using positive vocabulary and tone
       - Maintaining the core message and intent
       - Making it constructive and helpful
       - Avoiding any negative, harsh, or offensive words
    5. You must provide your response strictly in the following JSON format:
    {
      "classification": "...",
      "filtered_message": "..."
    }
    Do not include any other text, explanations, or markdown formatting.
    """

    try:
        # 2. Send the request to the Ollama API
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': message},
            ],
            # We explicitly ask for JSON output
            format='json', 
        )

        # 3. Parse the JSON response from the model
        # The content is in response['message']['content']
        analysis = json.loads(response['message']['content'])
        
        classification = analysis.get("classification", "Unknown")
        filtered_message = analysis.get("filtered_message", "Error processing message.")

        print(f"Sentiment: {classification} 😊")
        print(f"Final Message: {filtered_message}")

    except json.JSONDecodeError:
        print("Error: The model did not return valid JSON.")
        print(f"Raw model output: {response['message']['content']}")
    except Exception as e:
        print(f"An error occurred while contacting the Ollama API: {e}")
        print("Please ensure Ollama is running and the model is available.")


# --- Examples of how to use the new LLM-based function ---

if __name__ == "__main__":
    print("--- Testing the LLM-based Chat Filter with Positive/Neutral Conversion ---")

    # Test toxic messages (should be converted to positive/neutral)
    filter_message_with_llm("You are a stupid ass, I hate you.")
    filter_message_with_llm("This is terrible and awful!")
    filter_message_with_llm("Why can't you just get it right for once, you're so useless.")
    filter_message_with_llm("I'm so angry and frustrated with this situation!")
    
    # Test negative messages (should be converted to positive/neutral)
    filter_message_with_llm("I don't like this at all.")
    filter_message_with_llm("This is disappointing and bad.")
    filter_message_with_llm("I'm not happy with the results.")
    
    # Test positive messages (should stay the same)
    filter_message_with_llm("I love this! This is a great day.")
    filter_message_with_llm("I'm feeling absolutely fantastic today!")
    
    # Test neutral messages (should stay the same)
    filter_message_with_llm("It's ok, I guess. Not great, not bad.")
    filter_message_with_llm("The weather is fine today.")
