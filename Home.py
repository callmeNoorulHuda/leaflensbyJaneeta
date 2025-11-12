import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Leaf Disease Detection",
    page_icon="🌿",
    layout="centered"
)

# Hide default Streamlit elements
hide_st_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    </style>
"""
st.markdown(hide_st_style, unsafe_allow_html=True)

# -------------------- PAGE TITLE --------------------
st.title("🌿 Leaf Disease Detection System")
st.write("Upload a leaf image to detect its disease automatically.")

# -------------------- LOAD MODEL --------------------
@st.cache_resource
def load_model():
    model = tf.keras.models.load_model("inception_plantvillage.h5")
    return model

model = load_model()

# -------------------- CLASS NAMES --------------------
class_names = [
    "Apple___Apple_scab", "Apple___Black_rot", "Apple___Cedar_apple_rust", "Apple___healthy",
    "Blueberry___healthy", "Cherry_(including_sour)___Powdery_mildew", "Cherry_(including_sour)___healthy",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot", "Corn_(maize)___Common_rust_",
    "Corn_(maize)___Northern_Leaf_Blight", "Corn_(maize)___healthy", "Grape___Black_rot",
    "Grape___Esca_(Black_Measles)", "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)", "Grape___healthy",
    "Orange___Haunglongbing_(Citrus_greening)", "Peach___Bacterial_spot", "Peach___healthy",
    "Pepper,_bell___Bacterial_spot", "Pepper,_bell___healthy", "Potato___Early_blight", "Potato___Late_blight",
    "Potato___healthy", "Raspberry___healthy", "Soybean___healthy", "Squash___Powdery_mildew",
    "Strawberry___Leaf_scorch", "Strawberry___healthy", "Tomato___Bacterial_spot", "Tomato___Early_blight",
    "Tomato___Late_blight", "Tomato___Leaf_Mold", "Tomato___Septoria_leaf_spot",
    "Tomato___Spider_mites Two-spotted_spider_mite", "Tomato___Target_Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus", "Tomato___Tomato_mosaic_virus", "Tomato___healthy"
]

# -------------------- IMAGE PREPROCESSING --------------------
def preprocess_image(image):
    image = image.resize((224, 224))
    image = np.array(image) / 255.0
    image = np.expand_dims(image, axis=0)
    return image

# -------------------- PREDICTION --------------------
def predict_disease(image):
    processed_img = preprocess_image(image)
    preds = model.predict(processed_img)
    predicted_class = np.argmax(preds[0])
    disease_name = class_names[predicted_class]
    confidence = np.max(preds[0]) * 100
    return disease_name, confidence

# -------------------- FILE UPLOAD --------------------
uploaded_file = st.file_uploader("📤 Upload a leaf image (JPG, JPEG, PNG)", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    
    # Display centered image with medium width
    st.image(image, caption="Uploaded Leaf Image", use_container_width=False, width=400)
    
    # Automatic prediction after upload
    with st.spinner("Analyzing image..."):
        try:
            disease, confidence = predict_disease(image)
            st.success(f"✅ **Detected Disease:** {disease}")
            st.info(f"Confidence: {confidence:.2f}%")
        except Exception as e:
            st.error(f"❌ Error during prediction: {e}")

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>© 2025 Leaf Disease Detection System | Powered by TensorFlow & Streamlit</p>",
    unsafe_allow_html=True
)
