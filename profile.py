import streamlit as st
import pandas as pd

USERS_FILE = "data/users.csv"
APPOINT_FILE = "data/appointments.csv"
RATING_FILE = "data/ratings.csv"


def profile_page(user_email):

    st.header("👤 My Profile")

    # -------- USER INFO --------
    users = pd.read_csv(USERS_FILE)
    user_data = users[users["email"] == user_email].iloc[0]

    st.subheader("📌 Account Info")

    new_name = st.text_input("Name", user_data["name"])
    new_pass = st.text_input("New Password", type="password")

    if st.button("Update Profile"):
        users.loc[users["email"] == user_email, "name"] = new_name

        if new_pass.strip() != "":
            users.loc[users["email"] == user_email, "password"] = new_pass

        users.to_csv(USERS_FILE, index=False)
        st.success("Profile Updated!")

    st.divider()

    # -------- APPOINTMENT HISTORY --------
    st.subheader("📅 Appointment History")

    try:
        apps = pd.read_csv(APPOINT_FILE)
        my_apps = apps[apps["student_email"] == user_email]

        if not my_apps.empty:
            st.dataframe(my_apps)
        else:
            st.info("No appointments yet")

    except:
        st.info("No appointment data")

    st.divider()

    # -------- RATINGS HISTORY --------
    st.subheader("⭐ My Ratings")

    try:
        ratings = pd.read_csv(RATING_FILE)
        my_rates = ratings[ratings["student_email"] == user_email]

        if not my_rates.empty:
            st.dataframe(my_rates)
        else:
            st.info("No ratings submitted")

    except:
        st.info("No ratings data")
    # -------- MENTOR NOTES --------
    st.divider()
    st.subheader("📝 Mentor Notes & Feedback")

    try:
        notes = pd.read_csv("data/mentor_notes.csv")
        my_notes = notes[notes["student_email"] == user_email]

        if not my_notes.empty:
            for _, row in my_notes.iterrows():
                st.markdown(
                    f"""
                    **Mentor:** {row['mentor_name']}  
                    **Date:** {row['date']}  
                    **Notes:**  
                    {row['notes']}
                    ---
                    """
                )
        else:
            st.info("No mentor notes available yet")

    except:
        st.info("No mentor notes found")
