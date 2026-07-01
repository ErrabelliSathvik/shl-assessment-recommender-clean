from fastapi import FastAPI
from pydantic import BaseModel

from retriever import retrieve
from llm import ask_gemini

app = FastAPI()

from fastapi.responses import HTMLResponse

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>SHL Assessment Recommender</h1>
    <p>API is running successfully.</p>

    <p>Available endpoints:</p>

    <ul>
      <li>GET /health</li>
      <li>POST /chat</li>
    </ul>
    """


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

    # Ask for clarification if the request is too vague
    if len(latest_message.split()) < 5:
        return {
            "reply": "Could you provide more details such as the role, experience level, or skills required?",
            "recommendations": [],
            "end_of_conversation": False
        }

    # Retrieve relevant SHL assessments
    results = retrieve(latest_message, top_k=5)

    catalog = ""
    recommendations = []

    for item in results:
        catalog += f"""
Assessment: {item.get("name")}
Description: {item.get("description", "")}
URL: {item.get("link")}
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