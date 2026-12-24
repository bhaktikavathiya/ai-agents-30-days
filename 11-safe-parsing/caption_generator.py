import requests
import json

ollama_address = "http://localhost:11434/api/chat"

clip_topic = input("What is the clip about?")

request_body = {
    "model": "llama3.2:1b",
    "messages": [
        {
            "role": "system",
            "content": "You write captions for video clips. Reply only with JSON, in this shape: {\"caption\": \"...\", \"hashtags\": [\"...\", \"...\"]}. The caption must be under 15 words, with 3 hashtags.",
        },
        {"role":"user","content": clip_topic},
    ],
    "stream": False,
    "format":"json",
}

for attempt_number in range(3):
    response = requests.post(ollama_address, json=request_body, timeout=120)

    if response.status_code != 200:
        print("Request failed with status", response.status_code)
        print(response.text)
        exit()

    model_reply = response.json()["message"]["content"]
    
    try:
        caption_data = json.loads(model_reply)
        print("Caption:", caption_data.get("caption", "none"))
        print("Hashtags:", caption_data.get("hashtags", "none"))
        break
    except json.JSONDecodeError:
        print("The model did not return valid JSON")
else:
    print("All 3 attempts failed")