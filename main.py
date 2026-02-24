from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Put it in a .env file.")

client = OpenAI(api_key=api_key)
app = FastAPI()


class TranslationRequest(BaseModel):
    input_str: str


def translate_text(input_str: str) -> str:
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert translator who translates text from English to French and only return the translated text."
            },
            {"role": "user", "content": input_str},
        ],
        temperature=0,
    )
    return completion.choices[0].message.content


@app.post("/translate")
async def translate(request: TranslationRequest):
    try:
        translated_text = translate_text(request.input_str)
        return {"translated_text": translated_text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))