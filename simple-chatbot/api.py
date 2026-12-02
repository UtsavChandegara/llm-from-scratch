from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from main import get_simple_chat_response
from main import stream_chat_events

app = FastAPI()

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