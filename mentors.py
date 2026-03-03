import streamlit as st
import pandas as pd
from datetime import date

MENTOR_FILE = "data/mentors.csv"
APPOINT_FILE = "data/appointments.csv"
RATING_FILE = "data/ratings.csv"


def load_csv(file, cols):
    try:
        return pd.read_csv(file)
    except:
        return pd.DataFrame(columns=cols)


def mentors_page(user_email, domain_filter=None):

    st.header("👨‍🏫 Mentors")

    mentors = pd.read_csv(MENTOR_FILE)

    if domain_filter is not None:
        mentors = mentors[mentors["domain"] == domain_filter]

    appointments = load_csv(
        APPOINT_FILE,
        ["student_email", "mentor_name", "date"]
    )

    ratings = load_csv(
        RATING_FILE,
        ["student_email", "mentor_name", "rating"]
    )

    for i, m in mentors.iterrows():

        with st.container():

            st.subheader(m["mentor_name"])
            st.write("Domain:", m["domain"])
            st.write("Experience:", m["experience"], "years")
            st.write("About:", m["about"])

            st.divider()

            # -------- BOOKING --------
            st.write("📅 Book Appointment")

            selected_date = st.date_input(
                f"Select Date {i}",
                min_value=date.today(),
                key=f"date{i}"
            )

            if st.button(f"Book with {m['mentor_name']}", key=f"book{i}"):

                new_app = pd.DataFrame([[
                    user_email,
                    m["mentor_name"],
                    selected_date
                ]], columns=[
                    "student_email",
                    "mentor_name",
                    "date"
                ])

                appointments = pd.concat([appointments, new_app])
                appointments.to_csv(APPOINT_FILE, index=False)

                st.success("Appointment Booked!")

            # -------- RATING --------
            st.write("⭐ Rate Mentor")

            rating = st.slider(
                f"Rate {m['mentor_name']}",
                1, 5, 3,
                key=f"rate{i}"
            )

            if st.button(f"Submit Rating {m['mentor_name']}", key=f"ratebtn{i}"):

                new_rate = pd.DataFrame([[
                    user_email,
                    m["mentor_name"],
                    rating
                ]], columns=[
                    "student_email",
                    "mentor_name",
                    "rating"
                ])

                ratings = pd.concat([ratings, new_rate])
                ratings.to_csv(RATING_FILE, index=False)

                st.success("Rating Submitted!")

            # -------- NOTES --------
            st.write("📝 Mentor Session Notes")

            note = st.text_area(
                f"Notes for {m['mentor_name']}",
                key=f"note{i}"
            )

            if st.button(f"Save Notes {m['mentor_name']}", key=f"notebtn{i}"):

                notes_df = load_csv(
                    "data/mentor_notes.csv",
                    ["student_email", "mentor_name", "date", "notes"]
                )

                new_note = pd.DataFrame([[
                    user_email,
                    m["mentor_name"],
                    selected_date,
                    note
                ]], columns=[
                    "student_email",
                    "mentor_name",
                    "date",
                    "notes"
                ])

                notes_df = pd.concat([notes_df, new_note])
                notes_df.to_csv("data/mentor_notes.csv", index=False)

                st.success("Mentor notes saved!")

            st.markdown("---")