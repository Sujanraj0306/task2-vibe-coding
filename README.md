# LLM-Based Chat Content Moderation

A Python application that uses a local Large Language Model (LLM) via Ollama to analyze and filter chat messages for toxicity. The system can classify messages as Positive, Neutral, Negative, or Toxic, and automatically rewrite toxic messages to be polite while preserving the original intent.

## Features

- **Intelligent Content Analysis**: Uses LLM to understand context and nuance, not just keyword matching
- **Automatic Message Filtering**: Rewrites toxic messages to be polite and constructive
- **Sentiment Classification**: Categorizes messages into Positive, Neutral, Negative, or Toxic
- **Local Processing**: Runs entirely on your local machine using Ollama
- **JSON Output**: Structured responses for easy integration

## Prerequisites

1. **Ollama**: Make sure you have Ollama installed and running
   - Download from: https://ollama.ai/
   - Install a model like Gemma 2: `ollama pull gemma2:9b`

2. **Python**: Python 3.7 or higher

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Run the script to test with example messages:

```bash
python llm_filter.py
```

### Using in Your Code

```python
from llm_filter import filter_message_with_llm

# Analyze and filter a message
filter_message_with_llm("Your message here")
```

### Expected Output

```
--- Testing the LLM-based Chat Filter ---

Original Message: 'You are a stupid ass, I hate you.'
Sentiment: Toxic 😡
Final Message: I am feeling very frustrated with you.

Original Message: 'I love this! This is a great day.'
Sentiment: Positive 😊
Final Message: I love this! This is a great day.
```

## Configuration

Edit the `MODEL_NAME` variable in `llm_filter.py` to use your preferred model:

```python
MODEL_NAME = 'gemma2:9b'  # Replace with your model name
```

## How It Works

1. **Prompt Engineering**: The system uses a carefully crafted prompt to guide the LLM's behavior
2. **LLM Interaction**: Messages are sent to your local Ollama API with specific instructions
3. **Structured Output**: The LLM returns analysis in JSON format for easy parsing
4. **Message Processing**: Toxic messages are automatically rewritten to be polite and constructive

## Troubleshooting

- **"Model not found"**: Ensure your Ollama model is downloaded and running
- **"Connection error"**: Make sure Ollama is running in the background
- **"Invalid JSON"**: The model might not be following the prompt correctly; try a different model

## License

This project is open source and available under the MIT License.
# task2-vibe-coding
# task2-vibe-coding
