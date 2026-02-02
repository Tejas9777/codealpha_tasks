import streamlit as st
from chatbot import get_best_answer

st.title("🤖 FAQ Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Ask your question:")

if st.button("Send") and user_input:
    answer = get_best_answer(user_input)
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Bot", answer))

for role, text in st.session_state.history:
    st.write(f"**{role}:** {text}")
