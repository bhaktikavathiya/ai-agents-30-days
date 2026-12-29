from dotenv import load_dotenv
from google import genai
from google.genai import types
from file_tools import list_files, count_files, read_file

load_dotenv("../.env", override=True)

client = genai.Client()

question = input("Ask about your folder: ")

response = client.models.generate_content(
    model="gemini-helium",
    contents=question,
    config=types.GenerateContentConfig(tools=[list_files, count_files, read_file]),
)

print(response.text)