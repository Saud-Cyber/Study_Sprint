import streamlit as st
import random
import time

# Page Config
st.set_page_config(page_title="StudySprint", layout="wide")

# Title
st.title("📘 StudySprint – 24x7 Academic Help")

# Sidebar Navigation
menu = st.sidebar.selectbox("Navigation", ["Home", "Student", "Expert"])

# ---------------- HOME PAGE ----------------
if menu == "Home":
    st.header("🚀 Welcome to StudySprint")

    st.write("""
    StudySprint is a 24x7 academic help platform where students can:
    
    ✅ Get instant doubt solving  
    ✅ Connect with subject experts  
    ✅ Pay only for short sessions  
    """)

    st.subheader("💡 How it Works")
    st.write("""
    1. Post your doubt (text/image)  
    2. Get matched with an expert  
    3. Start a quick session (10–20 mins)  
    """)

    st.subheader("🌟 Why StudySprint?")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("⚡ Instant Help")

    with col2:
        st.write("💰 Affordable")

    with col3:
        st.write("📚 Exam Focused")

# ---------------- STUDENT PAGE ----------------
elif menu == "Student":
    st.header("📚 Post Your Doubt")

    doubt = st.text_area("✍️ Enter your doubt:")
    file = st.file_uploader("📷 Upload image (optional)", type=["png", "jpg", "jpeg"])

    if st.button("🔍 Find Expert"):
        if doubt == "" and file is None:
            st.warning("⚠️ Please enter a doubt or upload an image")
        else:
            st.info("⏳ Finding the best expert for you...")
            time.sleep(2)

            experts = [
                {"name": "Rahul – Math Expert", "price": 50, "rating": "4.8⭐"},
                {"name": "Anjali – Physics Expert", "price": 60, "rating": "4.7⭐"},
                {"name": "Aman – Coding Expert", "price": 70, "rating": "4.9⭐"}
            ]

            selected = random.choice(experts)

            st.success(f"✅ Connected to {selected['name']}")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"💰 Price: ₹{selected['price']}")
            with col2:
                st.write("⏱ Duration: 15 mins")
            with col3:
                st.write(f"⭐ Rating: {selected['rating']}")

            st.divider()

            # Chat Section
            st.subheader("💬 Chat with Expert")

            if "chat" not in st.session_state:
                st.session_state.chat = []

            user_msg = st.text_input("You:", key="user_input")

            if st.button("Send"):
                if user_msg:
                    st.session_state.chat.append(("You", user_msg))
                    st.session_state.chat.append(("Expert", "I understand your doubt. Let me explain step by step."))

            for sender, msg in st.session_state.chat:
                if sender == "You":
                    st.write(f"🧑 {sender}: {msg}")
                else:
                    st.write(f"👨‍🏫 {sender}: {msg}")

# ---------------- EXPERT PAGE ----------------
elif menu == "Expert":
    st.header("🧑‍🏫 Expert Dashboard")

    st.subheader("📩 Incoming Requests")

    requests = [
        "Student needs help in Calculus",
        "Student has doubt in Physics numericals",
        "Student needs help with Python code"
    ]

    for req in requests:
        st.write(f"📌 {req}")

    if st.button("✅ Accept Request"):
        st.success("Session Started!")

        st.subheader("💬 Chat with Student")

        if "expert_chat" not in st.session_state:
            st.session_state.expert_chat = []

        expert_msg = st.text_input("Reply to student:", key="expert_input")

        if st.button("Send Reply"):
            if expert_msg:
                st.session_state.expert_chat.append(("Expert", expert_msg))
                st.session_state.expert_chat.append(("Student", "Thank you, I understood!"))

        for sender, msg in st.session_state.expert_chat:
            if sender == "Expert":
                st.write(f"👨‍🏫 {sender}: {msg}")
            else:
                st.write(f"🧑 {sender}: {msg}")