import truststore
truststore.inject_into_ssl()
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(timeout=30.0,max_retries=0)

text = input("הכניסי טקסט לסיכום")

response = client.responses.create(
    model = "gpt-4o-mini",
    instructions = "סכם את הטקסט שקבלת בערית בצורה קצרה וברורה.",
    input = text
)
print("סיכום")
print(response.output_text)