import streamlit as st

st.set_page_config(page_title="About Us - Leaf Disease Detection", page_icon="ℹ️")

st.title("🌿 About Leaf Disease Detection System")
st.write("---")

st.subheader("🌱 What is Leaf Disease Detection?")
st.write("""
The **Leaf Disease Detection System** is an AI-based solution designed to help farmers, 
gardeners, and researchers quickly identify plant diseases by analyzing leaf images.
Using a **deep learning model (InceptionV3)** trained on the **PlantVillage dataset**, 
this system can detect over **38 types of plant diseases and healthy leaves**.

By simply uploading an image of a leaf, the system can instantly predict whether the 
plant is healthy or infected — and if infected, it identifies the exact disease.
""")

st.subheader("💡 Why is it Important?")
st.write("""
Plants are essential to human life — they provide food, oxygen, and raw materials.  
However, plant diseases cause **huge losses in agriculture every year**.

Traditional disease detection requires expert knowledge and time.  
With this AI-powered tool:
- 🌾 Farmers can identify issues early and save crops.  
- 🧑‍🌾 Gardeners can monitor plant health easily.  
- 🧪 Researchers can study plant conditions more efficiently.

This system promotes **smart agriculture** and helps reduce **crop damage and pesticide misuse**, 
making farming more sustainable.
""")

st.subheader("🧠 Technology Behind It")
st.write("""
- **Framework:** TensorFlow / Keras  
- **Interface:** Streamlit  
- **Model:** InceptionV3 (Pretrained on ImageNet, fine-tuned on PlantVillage)  
- **Input Image Size:** 224 × 224 pixels  
- **Output:** 38 Disease Classes (including healthy plants)
""")
# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>© 2025 Leaf Disease Detection System | Powered by TensorFlow & Streamlit</p>",
    unsafe_allow_html=True
)
