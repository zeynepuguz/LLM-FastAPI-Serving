# 🌍 LLM Translation API (FastAPI + OpenAI)

A simple LLM-powered translation API built with **FastAPI** and **OpenAI GPT-4o-mini**.

This project exposes a REST API endpoint that translates English text into French using an LLM.

---

## 🚀 Features

- FastAPI REST API
- OpenAI GPT integration
- Environment variable management with `.env`
- Automatic Swagger documentation
- Clean and minimal project structure

---

---

## 🔐 Environment Setup

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxx
```

⚠️ Do not commit `.env` to GitHub.

Add this to `.gitignore`:

```
.env
__pycache__/
```

---

## 📦 Installation

```bash
pip install fastapi uvicorn openai python-dotenv
```

---

## ▶️ Run the API

```bash
uvicorn main:app --reload
```

Server runs at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Endpoint

### POST `/translate`

Translates English text into French.

### Request Body

```json
{
  "input_str": "It was a sunny Sunday."
}
```

### Example Response

```json
{
  "translated_text": "C'était un dimanche ensoleillé."
}
```

---

## 🖥 Swagger UI Example

Below is the interactive FastAPI documentation:

![Swagger Example](assets/image.png)

---

## 🧠 How It Works

1. User sends a POST request with English text.
2. FastAPI validates input using Pydantic.
3. OpenAI client sends prompt to `gpt-4o-mini`.
4. Model returns translated French text.
5. API responds with JSON output.

---

## 🧪 Local Script Test

You can also test translation without running FastAPI:

```bash
python test.py
```

---

## 📈 Future Improvements

- Docker support
- Authentication layer
- Rate limiting
- Multi-language support
- Logging & monitoring

---

## 🏁 Author

Built as a hands-on practice project for serving LLM applications with FastAPI.
