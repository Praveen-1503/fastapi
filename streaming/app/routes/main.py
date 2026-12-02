from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from streaming.app.services.llm_service import stream_gemini_response

app = FastAPI()

@app.post("/chat/stream")
async def chat_stream():
    
    return StreamingResponse(
        stream_gemini_response("What is AI in 3 lines?"),
        media_type="text/event-stream"
    )