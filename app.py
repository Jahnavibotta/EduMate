import streamlit as st
import pandas as pd
import os
from chatbot import chatbot
from mentors import mentors_page
from profile import profile_page


USERS_FILE = "data/users.csv"

# ----------------------------
# Helper Functions
# ----------------------------
def load_users():
    if os.path.exists(USERS_FILE):
        return pd.read_csv(USERS_FILE)
    else:
        return pd.DataFrame(columns=["name", "email", "password"])

def save_user(name, email, password):
    df = load_users()
    new_user = pd.DataFrame([[name, email, password]],
                            columns=["name", "email", "password"])
    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(USERS_FILE, index=False)

def authenticate(email, password):
    df = load_users()
    user = df[(df["email"] == email) & (df["password"] == password)]
    return not user.empty

# ----------------------------
# Session State Setup
# ----------------------------
if "page" not in st.session_state:
    st.session_state.page = "landing"

if "user" not in st.session_state:
    st.session_state.user = None

# ----------------------------
# Landing Page
# ----------------------------
def landing():
    st.title("🎓 EduMate")
    st.subheader("AI Powered Career Guidance & Mentorship")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🚀 Get Started"):
            st.session_state.page = "register"

    with col2:
        if st.button("🔑 Login"):
            st.session_state.page = "login"

# ----------------------------
# Register Page
# ----------------------------
def register():
    st.header("📝 Register")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Submit"):
        if name and email and password:
            save_user(name, email, password)
            st.success("Account created! Please login.")
            st.session_state.page = "login"
        else:
            st.error("Fill all fields")

    if st.button("⬅ Back"):
        st.session_state.page = "landing"

# ----------------------------
# Login Page
# ----------------------------
def login():
    st.header("🔐 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login Now"):
        if authenticate(email, password):
            st.success("Login Successful!")
            st.session_state.user = email
            st.session_state.page = "dashboard"
        else:
            st.error("Invalid Credentials")

    if st.button("⬅ Back"):
        st.session_state.page = "landing"

# ----------------------------
# Dashboard Placeholder
# ----------------------------

def dashboard():
    st.title("🎓 EduMate Dashboard")

    default_menu = st.session_state.get("dashboard_menu", "AI Bot")

    menu = st.sidebar.radio(
        "Select Module",
        ["AI Bot", "Mentors", "Profile", "Logout"],
        index=["AI Bot", "Mentors", "Profile", "Logout"].index(default_menu)
    )
    if menu == "AI Bot":
        chatbot()
    elif menu == "Mentors":

        domain_filter = None

        if "recommended_domain" in st.session_state:
            domain_filter = st.session_state.recommended_domain

        mentors_page(st.session_state.user, domain_filter)

    elif menu == "Profile":
        profile_page(st.session_state.user)
    elif menu == "Logout":
        st.session_state.user = None
        st.session_state.page = "landing"
    st.session_state.dashboard_menu = menu

# ----------------------------
# Page Router
# ----------------------------
if st.session_state.page == "landing":
    landing()

elif st.session_state.page == "register":
    register()

elif st.session_state.page == "login":
    login()

elif st.session_state.page == "dashboard":
    dashboard()