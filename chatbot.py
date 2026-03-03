import streamlit as st
import pandas as pd
from ml.domain_model import predict_domain
from recommender import recommend_mentors


QUESTIONS_FILE = "data/questions.csv"

def chatbot():
    st.header("🤖 AI Career Assistant")

    questions = pd.read_csv(QUESTIONS_FILE)

    if "q_index" not in st.session_state:
        st.session_state.q_index = 0
        st.session_state.answers = []

    if st.session_state.q_index < len(questions):

        q = questions.iloc[st.session_state.q_index]

        st.subheader(q["question"])

        options = [
            (q["option1"], q["dom1"]),
            (q["option2"], q["dom2"]),
            (q["option3"], q["dom3"]),
            (q["option4"], q["dom4"])
        ]

        for index, (text, domain) in enumerate(options):
            if st.button(text):
                st.session_state.answers.append(index)
                st.session_state.q_index += 1
                st.rerun()




    else:

        st.success("Assessment Complete!")

        answers = st.session_state.answers

        domain = predict_domain(answers)

        st.subheader(f"🎯 Recommended Domain: {domain}")

        st.session_state.recommended_domain = domain