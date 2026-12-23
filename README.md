# AI Chatbot - Gemini-Powered

A multi turn AI chatbot built with Python and Streamlit.

## Badges

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-orange.svg)](https://streamlit.io)
[![Gemini](https://img.shields.io/badge/Gemini-Flash--Lite-green.svg)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://MIT.in)

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core language |
| Streamlit | Frontend (web UI) |
| Google GenAI SDK | AI backend (Gemini API) |
| python-dotenv | Secure API key management |

## Features

- Multi-turn conversation (server-side memory)
- Streaming responses (real-time text)
- Fast model (Gemini Flash-Lite, sub-1s first token)
- Secure key handling (.env + .gitignore)

## Project Structure

```
ai-chatbot/
├── app.py              # Main application
├── .env                # API key (NOT pushed)
├── .gitignore          # Excludes .env and cache
├── requirements.txt    # Dependencies
└── README.md           # This file
```

## How to Run

### 1. Clone
```
git clone https://github.com/YOUR_USERNAME/ai-chatbot.git
cd ai-chatbot
```

### 2. Create `.env`
```
GEMINI_API_KEY=your_key_here
```

### 3. Install
```
pip install -r requirements.txt
```

### 4. Run
```
python -m streamlit run app.py
```

## What I Learned

- LLM API interaction (request → streaming → chaining)
- Session state in Streamlit
- Secure key management
- Git version control

## Author

**Nagesha** — Bengaluru, India
