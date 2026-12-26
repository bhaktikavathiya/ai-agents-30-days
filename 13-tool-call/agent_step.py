import requests
from tools import list_files, list_files_tool_description
from tools import count_files, count_files_tool_description

ollama_address = "http://localhost:11434/api/chat"

messages = [
    {"role": "user", "content": "How many files are in C:/Users/admin/OneDrive/Desktop"}
]

request_body = {
    "model": "llama3.2:1b",
    "messages": messages,
    "tools": [list_files_tool_description, count_files_tool_description],
    "stream": False,
}

response = requests.post(ollama_address, json=request_body, timeout=120)
assistant_message = response.json()["message"]

print(assistant_message)

tool_call = assistant_message["tool_calls"][0]
tool_name = tool_call["function"]["name"]
tool_arguments = tool_call["function"]["arguments"]

if tool_name == "list_files":
    tool_result = list_files(tool_arguments["folder_path"])
elif tool_name == "count_files":
    tool_result = count_files(tool_arguments["folder_path"])
else:
    tool_result = "Unknown tool"

print("Tool result:", tool_result)

messages.append(assistant_message)
messages.append({
    "role": "tool",
    "tool_name": tool_name,
    "content": str(tool_result),
})

second_request_body = {
    "model": "llama3.2:1b",
    "messages": messages,
    "tools": [list_files_tool_description, count_files_tool_description],
    "stream": False,
}

second_response = requests.post(ollama_address, json=second_request_body, timeout=120)
print("Final answer:", second_response.json()["message"]["content"])