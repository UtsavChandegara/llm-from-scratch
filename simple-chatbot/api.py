from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel
from main import get_simple_chat_response
from main import stream_chat_events

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return FileResponse(Path(__file__).parent / "index.html")

@app.get("/health")
def status():
    return {"status":"running"}

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    # Extract the message from the ChatRequest object
    user_message = request.message
    chat_response = get_simple_chat_response(user_message)
    return StreamingResponse(
        format_sse_events(chat_response),
        media_type="text/event-stream"
    )

def format_sse_events(chat_response):
    for event, data in stream_chat_events(chat_response):
        yield f"event: {event}\ndata: {data}\n\n"