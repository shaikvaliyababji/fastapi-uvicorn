from fastapi import FastAPI
from chatbot import get_reply

app = FastAPI()

@app.post("/chat")
def chat(req: dict):
    return {"reply": get_reply(req["message"])}
