import requests

ollama_address = "http://localhost:11434/api/generate"

while True:
    user_message = input("You: ")

    if user_message == 'quit':
        break

    request_body = {
        "model":"llama3.2:1b",
        "prompt": user_message,
        "stream": False,
    }

    response = requests.post(ollama_address,json=request_body,timeout = 120)

    if response.status_code != 200:
        print("Request failed with status",response.status_code)
        print(response.text)
        continue

    print("Model:", response.json()["response"])