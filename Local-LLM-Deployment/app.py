
from fastapi import FastAPI
from pydantic import BaseModel
from ollama_service import generate_answer

app = FastAPI(
    title="Local LLM Chatbot",
    description="Chatbot powered by Ollama and Llama 3.2",
    version="1.0"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "Local LLM API is running"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    answer = generate_answer(request.message)

    return {
        "question": request.message,
        "answer": answer
    }
