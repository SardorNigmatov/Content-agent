# === Kutubxonalarni chaqirib olish ===
from fastapi import FastAPI
from pydantic import BaseModel
from graph_builder import graph_builder  # Graph yaratuvchi modul

# === FastAPI ilovasini yaratish ===
app = FastAPI()

# Graph obyektini yaratib olamiz
graph = graph_builder()

# === Request body modeli ===
class RequestBody(BaseModel):
    """
    Foydalanuvchi yuboradigan so‘rov modeli.
    Faqat 'topic' maydoni bo‘ladi.
    """
    topic: str

# === API endpoint ===
@app.post("/generate_post")
async def generate_post(request_body: RequestBody):
    """
    Foydalanuvchi yuborgan mavzu (topic) asosida:
    - LinkedIn posti matnini yaratadi
    - Thumbnail (rasm) generatsiya qiladi
    """
    # State ichiga mavzuni joylash
    state = {"topic": request_body.topic}

    # Graph ni ishga tushirish (asinxron)
    result = await graph.ainvoke(state)

    # Natijani JSON qaytarish
    return {
        "post_text": result.get("post_text", ""),   # Post matni
        "image_path": result.get("image_path", "")  # Rasm fayli yo‘li
    }
