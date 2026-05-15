import streamlit as st

st.set_page_config(page_title="AI Chatbot")

st.title("AI Chatbot with Memory")

user_input = st.text_input("Ask something:")

if user_input:
    st.write(f"You said: {user_input}")