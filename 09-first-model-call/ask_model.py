import requests

ollama_address = "http://localhost:11434/api/generate"

request_body = {
    "model": "llama3.2:1b",
    "prompt":"Explain what an AI agent is in one sentence.",
    "stream": False,
}

response = requests.post(ollama_address, json = request_body, timeout = 120)

if response.status_code != 200:
    print("Request failed with status", response.status_code)
    print(response.text)
    exit()

print(response.json()["response"])