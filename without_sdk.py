import truststore
truststore.inject_into_ssl()

import requests
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print("API key loaded:", bool(api_key))
text = input("הכניסי טקסט לסיכום: ")

url = "https://api.openai.com/v1/responses"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}
data = {
    "model":"gpt-4o-mini",
    "instructions": "סכם את הטקסט בעברית בצורה קצרה וברורה.",
    "input": text
}
print("שלח בקשה למודל")

response = requests.post(url, headers=headers, json=data,timeout=30)
result = response.json()
response.raise_for_status()
print("סיכום:")

for item in result["output"]:
    if item["type"] == "message":
        for content in item["content"]:
            if content["type"] == "output_text":
                print(content["text"])