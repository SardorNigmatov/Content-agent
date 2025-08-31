# === Kutubxonalarni chaqirish ===
import os
from mcp.server.fastmcp import FastMCP
from huggingface_hub import InferenceClient
from dotenv import load_dotenv  

# === .env fayldan o‘zgaruvchilarni yuklash ===
load_dotenv() 

HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    raise ValueError("❌ HF_TOKEN environment variable topilmadi. .env faylda belgilash kerak.")

# HuggingFace Inference API klientini yaratamiz
client = InferenceClient(provider="nebius", api_key=HF_TOKEN)

# MCP server nomi
mcp = FastMCP("ImageGen")

# === Asosiy funksiya: rasm generatsiya qilish ===
@mcp.tool()
def generate_image(prompt: str, model: str = "black-forest-labs/FLUX.1-schnell") -> str:
    """
    Prompt asosida HuggingFace Inference API yordamida rasm yaratadi.
    Rasm 'outputs/' papkasiga saqlanadi va fayl yo‘lini qaytaradi.
    
    Parametrlar:
    - prompt (str): Rasm yaratish uchun matnli tavsif
    - model (str): HuggingFace modeli (default: FLUX.1-schnell)
    
    Qaytadi:
    - str: Saqlangan rasm faylining yo‘li
    """
    print(f"[ImageGen] Prompt bo‘yicha rasm yaratilmoqda: {prompt}")

    # Natija papkasini yaratish
    out_dir = os.environ.get("OUT_DIR", "outputs")
    os.makedirs(out_dir, exist_ok=True)

    # Fayl yo‘lini tayyorlash
    path = os.path.join(out_dir, "image.png")

    # HuggingFace orqali rasm generatsiya qilish
    image = client.text_to_image(prompt, model=model)

    # Rasmni saqlash
    image.save(path)
    print(f"[ImageGen] ✅ Rasm saqlandi: {path}")

    return path

# === MCP serverni ishga tushirish ===
if __name__ == "__main__":
    mcp.run(transport="stdio")
