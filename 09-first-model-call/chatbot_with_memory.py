import requests

ollama_address = "http://localhost:11434/api/chat"
conversation_history = []

while True:
    user_message = input("You: ")
    
    if user_message == 'quit':
        break

    conversation_history.append({
    "role": "user",
    "content": user_message,
    })

    request_body = {
    "model": "llama3.2:1b",
    "messages": conversation_history,
    "stream": False,
    }

    response = requests.post(ollama_address,json=request_body,timeout = 120)
    
    if response.status_code != 200:
        print("Request failed with status",response.status_code)
        print(response.text)
        continue

    model_reply = response.json()["message"]["content"]

    conversation_history.append({
        "role": "assistant",
        "content": model_reply,
    })

    print("Model:", model_reply)



