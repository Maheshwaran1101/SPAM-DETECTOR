import streamlit as st
import pickle
import base64

# Function to set background
def set_bg(image_file):
    with open(image_file, "rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()

    st.markdown(f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded}");
            background-size: cover;
            background-position: center;
        }}
        </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <style>
    h1, h2, h3, p {
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Call function
set_bg("bg.jpg")

# Load model and vectorizer
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Title
st.title("📧 Smart Spam Filter")

# Description
st.write("Enter your email text below to check whether it is Spam or Not Spam.")

# Input box
user_input = st.text_area("Enter Email Content")

# Button
if st.button("Check"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        # Transform input
        input_data = vectorizer.transform([user_input])
        prediction = model.predict(input_data)

        # Output result
        if prediction[0] == 1:
            st.error("🚫 This is a SPAM email")
        else:
            st.success("✅ This is NOT a spam email")
            
with open("README.md", "r", encoding="utf-8") as f:
    readme_text = f.read()

st.sidebar.title("📘 About Project")
st.sidebar.markdown(readme_text)