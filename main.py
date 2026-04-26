from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from aiogram import Bot

TOKEN = "8685139055:AAEioPXrMKmghpDtzogXnbgzSgOwMLlCtTQ"
CHANNEL = "@UZVIN77"

bot = Bot(TOKEN)
app = FastAPI()

sent_ids = set()
first_ids = {}
duplicates = []

class User(BaseModel):
    user_id: int

class Data(BaseModel):
    user_id: int
    id: str


@app.get("/")
async def home():
    with open("index.html", encoding="utf-8") as f:
        return HTMLResponse(f.read())


@app.post("/check_sub")
async def check_sub(user: User):
    try:
        member = await bot.get_chat_member(CHANNEL, user.user_id)
        if member.status in ["member", "administrator", "creator"]:
            return {"status": True}
    except:
        pass
    return {"status": False}


@app.post("/send")
async def send(data: Data):

    if data.user_id not in first_ids:
        first_ids[data.user_id] = data.id

    if data.id in sent_ids:
        duplicates.append(data.id)
        return {"message": "❌ Bu ID oldin yuborilgan"}

    sent_ids.add(data.id)
    return {"message": "✅ Qabul qilindi"}