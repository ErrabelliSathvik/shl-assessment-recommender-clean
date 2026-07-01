from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

from retriever import retrieve
from llm import ask_gemini

app = FastAPI()


@app.get("/")
def home():
    return FileResponse("page.html")


@app.get("/health")
def health():
    return {"status": "ok"}


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


@app.post("/chat")
def chat(request: ChatRequest):

    latest_message = request.messages[-1].content

    if len(latest_message.split()) < 5:
        return {
            "reply": "Could you provide more details such as the role, experience level, or skills required?",
            "recommendations": [],
            "end_of_conversation": False
        }

    results = retrieve(latest_message, top_k=5)

    catalog = ""
    recommendations = []

    for item in results:
        catalog += f"""
Assessment: {item.get('name')}
Description: {item.get('description', '')}
URL: {item.get('link')}
"""

        recommendations.append({
            "name": item.get("name"),
            "url": item.get("link"),
            "test_type": ", ".join(item.get("keys", []))
        })

    prompt = f"""
You are an SHL Assessment Recommendation Assistant.

Recommend ONLY assessments from the catalog below.

Explain briefly why each assessment is suitable.

CATALOG:
{catalog}

USER REQUEST:
{latest_message}
"""

    reply = ask_gemini(prompt)

    return {
        "reply": reply,
        "recommendations": recommendations,
        "end_of_conversation": False
    }