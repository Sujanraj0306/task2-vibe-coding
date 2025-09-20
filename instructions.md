Overview of the Solution
Instead of a fixed list of words, we'll now query the LLM to analyze the message. The new workflow will be:

Prerequisites: We'll need to install the official ollama Python library to easily communicate with your local model.

Prompt Engineering: We will craft a specific set of instructions (a "prompt") for the Gemma model. This prompt will ask the model to act as a content moderator.

LLM Interaction: Our Python function will send the user's message, wrapped in our prompt, to your local Ollama API.

Structured Output (JSON): We'll instruct the LLM to return its analysis in a clean, predictable JSON format. This makes it easy for our program to use the result.

Display Results: The script will then parse the LLM's response and display the message's classification and the filtered (or rewritten) content.

This approach is far more powerful because the LLM can identify toxicity even if it doesn't use specific keywords from a list, and it can understand when a typically "bad" word is used in a non-toxic context.

1. Prerequisites: Setup
First, you need to install the Python client for Ollama. Open your terminal or command prompt and run this command:

Bash

pip install ollama
Also, ensure that your Ollama application is running in the background and that you have the model downloaded.

(Note: As of my last update, "gemma3:12b" might be a future or custom model name. The latest official model is Gemma 2. I'll use gemma2:9b in the code, but you should replace it with the exact name of the model you have loaded in Ollama).

2. Code and Implementation
Here is the complete Python script. It defines a function that sends the chat message to your local LLM and processes the response.

Python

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
    You are an intelligent chat content moderator. Your task is to analyze a user's message.
    1. First, classify the message's sentiment into one of four categories: 'Positive', 'Neutral', 'Negative', or 'Toxic'.
    2. Second, if the message is 'Toxic', you MUST rewrite it to be polite and non-toxic while trying to preserve the original intent. 
    3. If the message is NOT 'Toxic', the 'filtered_message' should be EXACTLY the same as the original message.
    4. You must provide your response strictly in the following JSON format:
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

print("--- Testing the LLM-based Chat Filter ---")

filter_message_with_llm("You are a stupid ass, I hate you.")
filter_message_with_llm("I love this! This is a great day.")
filter_message_with_llm("It's ok, I guess. Not great, not bad.")
filter_message_with_llm("Why can't you just get it right for once, you're so useless.")
filter_message_with_llm("I'm feeling absolutely fantastic today!")

How to Run the Code
Save the code above into a file named llm_filter.py.

Make sure your Ollama application is running.

Open a terminal and run the script: python llm_filter.py

Expected Output
The output will be much more nuanced than the simple keyword filter. You should see something like this:

--- Testing the LLM-based Chat Filter ---

Original Message: 'You are a stupid ass, I hate you.'
Sentiment: Toxic 😡
Final Message: I am feeling very frustrated with you.

Original Message: 'I love this! This is a great day.'
Sentiment: Positive 😊
Final Message: I love this! This is a great day.

Original Message: 'It's ok, I guess. Not great, not bad.'
Sentiment: Neutral 😐
Final Message: It's ok, I guess. Not great, not bad.

Original Message: 'Why can't you just get it right for once, you're so useless.'
Sentiment: Toxic 😡
Final Message: I'm frustrated, I'd appreciate it if you could get this right.

Original Message: 'I'm feeling absolutely fantastic today!'
Sentiment: Positive 😊
Final Message: I'm feeling absolutely fantastic today!