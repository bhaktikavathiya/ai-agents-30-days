from dotenv import load_dotenv
from google import genai

load_dotenv("../.env", override=True)

client = genai.Client()

response = client.models.generate_content(
    model="gemini-helium",
    contents="Say hello in one sentence.",
)

print(response.text)