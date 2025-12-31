import logging

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from langchain_ollama import ChatOllama
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # "Relaxed" settings for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
model = ChatOllama(model="llama3.2")
logger = logging.getLogger("uvicorn")


# Defining the request Body Schema that way we ensure that
# Post body can only have a question parameter with a str value
class Query(BaseModel):
    question: str


# Function for streaming logic
async def generate_response(question: str):
    try:
        async for chunk in model.astream(question):
            yield chunk.content

    except Exception:
        logger.error(f"Stream error: {e}")
        yield "\n[System Error: Stream interrupted]"

    finally:
        logger.info("Stream ended.")


@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    with open("src/ai_book/index.html", "r") as f:
        return f.read()


@app.post("/")
async def stream_chat(query: Query):
    return StreamingResponse(generate_response(query.question), media_type="text/plain")


if __name__ == "__main__":
    print("Server is running on port 8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
