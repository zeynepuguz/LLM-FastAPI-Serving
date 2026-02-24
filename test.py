from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")

client = OpenAI(api_key=api_key)


def translate_text(input_str: str) -> str:
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert translator who translates text from English to French and only return the translated text."
            },
            {
                "role": "user",
                "content": input_str
            }
        ],
        temperature=0
    )

    return completion.choices[0].message.content


if __name__ == "__main__":
    try:
        result = translate_text("This is a test string to translate")
        print("\nTranslation:\n")
        print(result)
    except Exception as e:
        print("Error:", e)