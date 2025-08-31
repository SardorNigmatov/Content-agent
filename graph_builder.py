# === Kutubxonalarni chaqirish ===
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict, NotRequired

# Agentlarni import qilish
from agents.post_agent import post_node
from agents.image_agent import image_node

# === State (holat) tipini aniqlash ===
class State(TypedDict):
    """
    Graph bo‘ylab yuradigan ma’lumotlar.
    - topic: mavzu (majburiy)
    - post_text: yaratilgan post matni (ixtiyoriy)
    - image_path: yaratilgan rasm yo‘li (ixtiyoriy)
    """
    topic: str
    post_text: NotRequired[str]
    image_path: NotRequired[str]

# === Graph builder funksiyasi ===
def graph_builder():
    """
    Graph (graf) tuzadi:
    START → post_node → image_node → END
    """
    # Graph obyektini yaratish
    graph = StateGraph(State)

    # Node (tugunlar) qo‘shish
    graph.add_node("post", post_node)    # Avval post yaratiladi
    graph.add_node("image", image_node)  # Keyin rasm generatsiya qilinadi

    # Edge (bog‘lanishlar) qo‘shish
    graph.add_edge(START, "post")        # START dan post tuguniga
    graph.add_edge("post", "image")      # post tugunidan image tuguniga
    graph.add_edge("image", END)         # image tugunidan END ga

    # Graphni kompilyatsiya qilish
    return graph.compile()
