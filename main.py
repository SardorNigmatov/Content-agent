# === Kutubxonalarni chaqirish ===
import asyncio
from dotenv import load_dotenv

# .env fayldagi konfiguratsiyalarni yuklash
load_dotenv()

# === Asosiy funksiya ===
async def main():
    """
    LinkedIn post va rasm generatsiya qilish uchun asosiy funksiya.
    - Foydalanuvchidan 'topic' (mavzu) olinadi
    - Graph ishga tushiriladi
    - Yakuniy natija konsolda chiqariladi
    """
    # Graph builder import qilish
    from graph_builder import graph_builder
    
    # Graph yaratish
    graph = graph_builder()
    
    # Foydalanuvchidan mavzu olish
    topic = input("📝 LinkedIn posti uchun mavzu kiriting: ")
    initial_state = {"topic": topic}   # Boshlang‘ich holat

    # Graphni ishga tushirish (asinxron chaqirish)
    final_state = await graph.ainvoke(initial_state)
    
    # Natijalarni konsolga chiqarish
    print("\n✅ Yaratilgan LinkedIn Post:\n")
    print(final_state["post_text"])
    print("\n🖼️ Thumbnail fayl yo‘li:\n")
    print(final_state["image_path"])

# === Asosiy ishga tushirish nuqtasi ===
if __name__ == "__main__":
    asyncio.run(main())
