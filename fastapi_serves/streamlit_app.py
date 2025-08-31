# === Kutubxonalarni chaqirish ===
import streamlit as st
import requests

# Backend API manzili
API_URL = "http://localhost:8080/generate_post"

# === Sahifa sozlamalari ===
st.set_page_config(page_title="LinkedIn Post Generator", page_icon="💼", layout="wide")

# === Yon panel (Sidebar) ===
with st.sidebar:
    st.header("⚙️ Sozlamalar")
    st.markdown("Bu ilova orqali siz professional **LinkedIn va Telegram post** yarata olasiz.")
    st.markdown("👉 Backend API manzili:")
    st.code(API_URL, language="bash")

# === Asosiy sarlavha ===
st.title("💼 LinkedIn va Telegram Post Generator")
st.markdown("Texnologiya trendlari va g‘oyalariga oid **professional postlar** yarating 🚀")

# Foydalanuvchidan mavzu olish
topic = st.text_input("✍️ LinkedIn va Telegram post uchun mavzu kiriting:")

# Tugma bosilganda ishlaydi
if st.button("✨ Post yaratish"):
    with st.spinner("⏳ Post yaratilmoqda..."):
        response = requests.post(API_URL, json={"topic": topic})
        data = response.json()

    # Agar rasm mavjud bo‘lsa – chiqaramiz
    if data.get("image_path"):
        st.image(
            data["image_path"],
            caption="🖼️ Yaratilgan Thumbnail",
            use_column_width=True
        )
    else:
        st.warning("⚠️ Rasm yaratilmagan.")

    # Postni kartochka ichida chiqarish
    st.subheader("📝 Yaratilgan LinkedIn Post:")
    st.markdown(
        f"""
        <div style="background-color:#f9f9f9; padding:15px; 
                    border-radius:10px; border:1px solid #ddd; 
                    box-shadow: 2px 2px 8px rgba(0,0,0,0.05);">
            {data['post_text']}
        </div>
        """,
        unsafe_allow_html=True
    )
