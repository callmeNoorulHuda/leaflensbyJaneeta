# 3_Chatbot.py
import streamlit as st
from google import genai

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title="Chatbot - Leaf Disease Help", page_icon="💬")
st.title("💬 Plant Leaf Disease Chatbot")
st.write("Ask a question about plant leaf diseases. (Only related to leaf disease detection.)")

# -------------------- SDK Setup --------------------
# ⚠️ Insert your real API key here:
API_KEY = "AIzaSyBK9LzsRY9M8fqZ3-4FBDRUhkzDOMK13ME"

# Initialize client
client = genai.Client(api_key=API_KEY)

def ask_gemini(prompt: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",  # or another available model
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error: {e}"

# -------------------- Chat UI --------------------
if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Your question:", placeholder="e.g. Why are tomato leaves yellow?")
if st.button("Send"):
    if user_input:
        st.session_state.history.append({"role": "user", "text": user_input})
        answer = ask_gemini(f"You are an expert in plant leaf diseases. Answer ONLY about leaf disease detection. Question: {user_input}")
        st.session_state.history.append({"role": "bot", "text": answer})

for msg in st.session_state.history:
    if msg["role"] == "user":
        st.write(f"**You:** {msg['text']}")
    else:
        st.write(f"**Bot:** {msg['text']}")

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>© 2025 Leaf Disease Detection System | Powered by TensorFlow & Streamlit</p>",
    unsafe_allow_html=True
)
