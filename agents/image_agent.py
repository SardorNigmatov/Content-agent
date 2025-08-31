# Kerakli kutubxonalarni chaqirib olamiz
from langchain_openai import ChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv

# .env fayldagi o‘zgaruvchilarni yuklaydi
load_dotenv()

# === 1. Agent sozlash funksiyasi ===
async def setup_image_agent():
    """
    Rasm yaratish agentini sozlash:
    - MultiServerMCPClient orqali image_server.py bilan bog‘lanadi
    - OpenAI Chat LLM ni ishlatadi
    - React agent yaratib qaytaradi
    """
    client = MultiServerMCPClient({
        "image": {
            "command": "python",                 # Python ishga tushadi
            "args": ["mcp_servers/image_server.py"],  # Rasm serveri
            "transport": "stdio",                # Standart IO orqali aloqa
        }
    })

    # Serverdan tools (vositalar) olish
    tools = await client.get_tools()

    # OpenAI modelini sozlash
    llm = ChatOpenAI(
        model="gpt-4o-mini",   # Model turi
        temperature=0.4        # Javoblarning kreativlik darajasi
    )

    # React agentni yaratish
    return create_react_agent(llm, tools)

# === 2. Rasm tuguni (node) ===
async def image_node(state: dict) -> dict:
    """
    LinkedIn posti uchun thumbnail (kichik rasm) yaratadi.
    state ichida 'post_text' bo‘lishi kerak.
    """
    # Agentni sozlash
    image_agent = await setup_image_agent()

    # Promptni tayyorlash
    prompt = f"Generate a thumbnail image for this LinkedIn post:\n{state.get('post_text', '')}"

    # Agar post_text bo‘sh bo‘lsa, xatolik chiqarish
    if not prompt.strip():
        raise ValueError("❌ image_node chaqirildi, ammo post_text topilmadi!")

    # Agentga murojaat qilish
    response = await image_agent.ainvoke({
        "messages": [
            {"role": "user", "content": prompt}
        ]
    })

    # Natija sifatida rasm yo‘lini qaytaradi
    return {"image_path": "outputs/image.png"}
