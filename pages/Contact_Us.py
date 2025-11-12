import streamlit as st

st.set_page_config(page_title="Contact Us - Leaf Disease Detection", page_icon="📞")

st.title("📞 Contact Us")
st.write("---")

st.write("""
If you have any questions, suggestions, or feedback about the **Leaf Disease Detection System**,  
feel free to reach out using the details below.
""")

st.subheader("📬 Contact Information")
st.write("""
- 📧 **Email:** support@leafdetect.com  
- 🌐 **Website:** [www.leafdetect.com](http://www.leafdetect.com)  
- 🏢 **Address:** Lahore, Pakistan  
- 🕒 **Response Time:** Within 24 hours (Mon–Fri)
""")

# -------------------- FOOTER --------------------
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray;'>© 2025 Leaf Disease Detection System | Powered by TensorFlow & Streamlit</p>",
    unsafe_allow_html=True
)
