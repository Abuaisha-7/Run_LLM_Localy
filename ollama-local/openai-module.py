from openai import OpenAI

# configure for local Ollama server
BASE_URL = "http://localhost:11434/v1"

# Initialize OpenAI client with custom base URL
client = OpenAI(base_url=BASE_URL, api_key="")  # No API key needed for local Ollama

# Define the model and prompts
MODEL_NAME = "qwen2.5-coder:1.5b"
PROMPTS = "Explain how transformers work."

# Prepare the chat messages
messages = [{"role": "user", "content": PROMPTS}]

# create a chat completion using the new SDK style
response = client.chat.completions.create(model=MODEL_NAME, messages=messages)

#print the model's reply
print(response.choices[0].message.content)