import uvicorn
from fastapi import FastAPI
from langchain_ollama import ChatOllama

app = FastAPI()
model = ChatOllama(model="llama3.2")


@app.get("/")
async def root():
    response = await model.ainvoke("Can you simply say 'test'?")
    return response.content


if __name__ == "__main__":
    print("Server is running on port 8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)
