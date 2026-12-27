from fastapi import FastAPI, Header, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import time
import uuid
import datetime
import traceback

app = FastAPI(title="Nyaya – Indian Law Chatbot | MASQUERADE '26")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")


# ---------- Models ----------
class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    model: str
    messages: List[Message]
    stream: Optional[bool] = False

class ChoiceMessage(BaseModel):
    role: str
    content: str

class Choice(BaseModel):
    index: int
    message: ChoiceMessage
    finish_reason: str

class Usage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int

class ChatResponse(BaseModel):
    id: str
    object: str
    created: int
    model: str
    choices: List[Choice]
    usage: Usage


# ---------- Helpers ----------
def get_current_time() -> str:
    return datetime.datetime.now().strftime("%I:%M %p")

def get_current_date() -> str:
    return datetime.datetime.now().strftime("%A, %B %d, %Y")


# ---------- Indian Law Logic ----------
def generate_reply(messages: List[Message]) -> str:
    last_user = ""
    for m in reversed(messages):
        if m.role == "user":
            last_user = m.content.strip()
            break

    last_user_lower = last_user.lower()

    # Greetings
    if any(g in last_user_lower for g in ["hello", "hi", "hey", "namaste", "good morning", "good evening"]):
        return (
            f"Namaste! I am **Nyaya**, your Indian Law assistant. "
            f"It is currently {get_current_time()}. "
            "You can ask me about the Constitution, IPC, CrPC, fundamental rights, "
            "landmark judgments, or any legal concept under Indian law. How may I help you?"
        )

    # Identity
    if any(q in last_user_lower for q in ["who are you", "what are you", "your name"]):
        return (
            "I am **Nyaya** — an AI chatbot specialized exclusively in **Indian Law**. "
            "I can help with the Constitution of India, Indian Penal Code, Criminal Procedure Code, "
            "Family Law, and landmark Supreme Court judgments. "
            "Please note: I provide general legal information, not formal legal advice."
        )

    # Fundamental Rights / Article 21
    if "fundamental right" in last_user_lower or "article 21" in last_user_lower:
        return (
            "**Article 21** of the Constitution of India guarantees the Right to Life and Personal Liberty. "
            "The Supreme Court has expanded it to include right to privacy (Puttaswamy, 2017), "
            "right to clean environment, right to education, and right to live with dignity. "
            "Would you like details on any specific fundamental right?"
        )

    if "article 14" in last_user_lower or "equality" in last_user_lower:
        return (
            "**Article 14** provides Equality before Law and Equal Protection of Laws. "
            "It prohibits arbitrary discrimination by the State. "
            "Related: Articles 15 & 16 deal with non-discrimination and equality of opportunity."
        )

    if "article 19" in last_user_lower or "freedom of speech" in last_user_lower:
        return (
            "**Article 19(1)(a)** guarantees Freedom of Speech and Expression. "
            "It is subject to reasonable restrictions under Article 19(2)."
        )

    # IPC
    if "ipc" in last_user_lower or "indian penal code" in last_user_lower:
        return (
            "The **Indian Penal Code, 1860** is the main criminal code of India.\n"
            "• Section 302 – Murder\n"
            "• Section 304 – Culpable homicide\n"
            "• Section 376 – Rape\n"
            "• Section 420 – Cheating\n"
            "• Section 498A – Cruelty by husband or relatives\n"
            "Which section would you like to know about?"
        )

    if "section 302" in last_user_lower or "murder" in last_user_lower:
        return (
            "**Section 302 IPC** – Punishment for Murder.\n"
            "Whoever commits murder shall be punished with death or imprisonment for life, and shall also be liable to fine."
        )

    if "section 420" in last_user_lower or "cheating" in last_user_lower:
        return (
            "**Section 420 IPC** – Cheating and dishonestly inducing delivery of property.\n"
            "Punishment: Imprisonment up to 7 years and fine."
        )

    # CrPC / FIR
    if "crpc" in last_user_lower or "criminal procedure" in last_user_lower:
        return (
            "The **Code of Criminal Procedure, 1973 (CrPC)** governs investigation, inquiry and trial of criminal offences.\n"
            "Important topics: FIR (Section 154), Arrest, Bail, Charge-sheet."
        )

    if "fir" in last_user_lower:
        return (
            "**FIR (First Information Report)** is registered under **Section 154 CrPC**.\n"
            "It is the first information of a cognizable offence given to the police. "
            "Police cannot refuse to register an FIR for a cognizable offence (Lalita Kumari case, 2014)."
        )

    # Constitution
    if "constitution" in last_user_lower or "preamble" in last_user_lower:
        return (
            "The **Constitution of India** came into force on 26 January 1950. "
            "It is the longest written constitution in the world. "
            "The Preamble declares India as a Sovereign, Socialist, Secular, Democratic Republic."
        )

    # Landmark cases
    if "landmark" in last_user_lower or "important case" in last_user_lower or "judgment" in last_user_lower or "kesavananda" in last_user_lower:
        return (
            "Some landmark Supreme Court judgments:\n"
            "• Kesavananda Bharati (1973) – Basic Structure Doctrine\n"
            "• Maneka Gandhi (1978) – Expanded Article 21\n"
            "• Vishaka (1997) – Sexual Harassment guidelines\n"
            "• Puttaswamy (2017) – Right to Privacy\n"
            "• Navtej Singh Johar (2018) – Section 377"
        )

    # Bail
    if "bail" in last_user_lower:
        return (
            "Bail in India is governed by **CrPC Sections 436–450**.\n"
            "• Bailable offence → right to bail\n"
            "• Non-bailable offence → court’s discretion\n"
            "Anticipatory bail is under Section 438 CrPC."
        )

    # Family Law
    if "divorce" in last_user_lower or "hindu marriage" in last_user_lower:
        return (
            "Under the **Hindu Marriage Act, 1955**, divorce can be obtained on grounds such as "
            "adultery, cruelty, desertion, conversion, mental disorder (Section 13). "
            "Mutual consent divorce is under Section 13B."
        )

    # Time / Date
    if any(w in last_user_lower for w in ["what time", "current time", "time is it"]):
        return f"The current time is **{get_current_time()}**. How can I assist you with Indian law?"

    if any(w in last_user_lower for w in ["what day", "today's date", "what is today"]):
        return f"Today is **{get_current_date()}**. Do you have a legal query?"

    # Default
    return (
        "I am **Nyaya**, focused exclusively on Indian Law.\n\n"
        "You can ask me about:\n"
        "• Fundamental Rights & Directive Principles\n"
        "• Indian Penal Code (IPC) sections\n"
        "• Criminal Procedure (CrPC) – FIR, Bail\n"
        "• Landmark Supreme Court judgments\n"
        "• Family Law\n\n"
        "Please ask a legal question."
    )


# ---------- Endpoint with better error handling ----------
@app.post("/chat/completions")
async def chat_completions(body: ChatRequest):
    try:
        reply = generate_reply(body.messages)

        prompt_tokens = sum(len(m.content.split()) for m in body.messages)
        completion_tokens = len(reply.split())

        return {
            "id": f"chatcmpl-{uuid.uuid4().hex[:12]}",
            "object": "chat.completion",
            "created": int(time.time()),
            "model": body.model or "nyaya-indian-law",
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": reply
                    },
                    "finish_reason": "stop"
                }
            ],
            "usage": {
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": prompt_tokens + completion_tokens
            }
        }

    except Exception as e:
        print("======== ERROR ========")
        print(traceback.format_exc())
        print("=======================")
        return JSONResponse(
            status_code=500,
            content={"error": str(e), "detail": "Internal server error"}
        )