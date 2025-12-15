from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# schemat danych przechodzących 

class Message(BaseModel):
    text: str

# endpoint główny
@app.get("/")
def read_root():
    return {"message": "Witaj w AI Engineering!"}

# endpoint do odbierania wiadomości
@app.post("/message/")
def echo_message(message: Message):
    return {"received_message": message.text}
