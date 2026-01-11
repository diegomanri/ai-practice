import logging
import os
from pathlib import Path

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, StreamingResponse
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

load_dotenv()

if "GOOGLE_API_KEY" not in os.environ:
    print("Warning: GOOGLE_API_KEY not found in environment variables!")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0.7)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # "Relaxed" settings for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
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

    except Exception as e:
        logger.error(f"Stream error: {e}")
        yield "\n[System Error: Stream interrupted]"

    finally:
        logger.info("Stream ended.")


BASE_DIR = Path(__file__).resolve().parent


@app.get("/", response_class=HTMLResponse)
async def serve_ui():
    index_path = BASE_DIR / "index.html"
    if not index_path.exists():
        return HTMLResponse(content="<h1>Error: index.html not found</h1>", status_code=404)
    with open(index_path, "r") as f:
        return f.read()


@app.post("/")
async def stream_chat(query: Query):
    return StreamingResponse(generate_response(query.question), media_type="text/plain")


if __name__ == "__main__":
    print("Server is running on port 8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
