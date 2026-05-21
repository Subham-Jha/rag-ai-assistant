from  history_aware_generation import ask_question
import streamlit as st

st.title("My RAG Assistant")
question=st.text_input("Ask a question")

if st.button("Ask"):
    answer = ask_question(question)
    st.write(answer)