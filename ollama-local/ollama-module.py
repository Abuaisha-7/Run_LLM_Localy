import ollama

#define the model and messages
model = "qwen2.5-coder:1.5b"
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "please write 500 word about AI technology and its impact on society."},
]

# create a chat completion using the ollama module
response = ollama.chat(model=model, messages=messages)

#print the model's reply
print(response["message"]["content"])