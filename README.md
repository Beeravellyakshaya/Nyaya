# Nyaya – Voice-Enabled Indian Law AI Chatbot

Nyaya is a full-stack Indian Law assistant built with FastAPI and the Web Speech API. It helps users explore Indian Constitution articles, Criminal Law (IPC/CrPC) topics, and landmark cases with hands-free voice support.

## Features
- **Legal Q&A:** Covers key topics across the Indian Constitution, Criminal Law (IPC/CrPC), Fundamental Rights, FIR, Bail, and Landmark Cases.
- **Voice Support (`en-IN`):** Integrated Web Speech API for voice-to-text queries and SpeechSynthesis for spoken responses.
- **Simple Mode:** One-click toggle to simplify legal explanations into plain language.
- **Responsive UI:** Dark-themed interface with categorized topic navigation, suggestion chips, and copy-to-clipboard actions.
- **Validated Backend:** Built with FastAPI and Pydantic to serve structured `/chat/completions` responses.

## Tech Stack
- **Backend:** Python, FastAPI, Pydantic, Uvicorn
- **Frontend:** HTML5, CSS3, JavaScript, Web Speech API

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the server:
   ```bash
   uvicorn main:app --reload
   ```
3. Open `http://127.0.0.1:8000` in your browser.
