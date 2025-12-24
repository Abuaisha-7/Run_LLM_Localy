import requests

url = "http://localhost:11434/api/chat"

data = {
    "model": "qwen2.5-coder:1.5b",
    "stream": False,
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "please write 500 word about AI technology and its impact on society."},
    ],
    }

response = requests.post(url, json=data)
response.raise_for_status()

#print the model's reply
print(response.json()["message"]["content"])