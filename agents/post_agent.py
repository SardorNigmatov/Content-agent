# === Kutubxonalarni chaqirib olish ===
from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

# .env fayldagi API kalitlarni yuklash
load_dotenv()

# === 1. LLM yaratish ===
llm = ChatOpenAI(
    model="gpt-4o-mini",   # OpenAI model turi
    temperature=0.4        # Javoblarning xilma-xilligi darajasi
)

# === 2. Prompt yaratish (system + human xabarlar) ===
post_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Siz texnologiya tendensiyalari va yangiliklari bo'yicha ixtisoslashgan professional LinkedIn va Telegram kontent yaratuvchisiz."
    ),
    (
        "human",
        "Quyidagi mavzu haqida aniq va qiziqarli LinkedIn va Telegram uchun post yozing: {topic}"
    ),
])

# === 3. Chain yaratish (prompt → llm) ===
post_chain = post_prompt | llm

# === 4. Node funksiyasi ===
def post_node(state: dict) -> dict:
    """
    LinkedIn posti yaratish uchun tugun (node).
    state ichida 'topic' kaliti bo‘lishi kerak.
    """
    # Modelga topic yuborish
    response = post_chain.invoke({"topic": state["topic"]})

    # Modeldan qaytgan matnni 'post_text' sifatida qaytarish
    return {"post_text": response.content}
