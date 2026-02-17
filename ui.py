import streamlit as st
import requests

st.title("MindMirror AI Mediator")

a = st.text_area("Person A")
b = st.text_area("Person B")

if st.button("Mediate"):
    r = requests.post(
        "http://127.0.0.1:8000/mediate",
        json={"speaker_a":a,"speaker_b":b}
    ).json()

    st.write("Emotion A:", r["emotion_a"])
    st.write("Emotion B:", r["emotion_b"])
    st.success(r["mediation"])
