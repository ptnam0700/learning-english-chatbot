#!/usr/bin/env python3
import os
from dotenv import load_dotenv
import streamlit as st
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize Azure OpenAI client
client = OpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY")
)

def fetch_chat_response(messages: list) -> str:
    """
    Send a list of messages (conversation) to Azure OpenAI and get assistant reply.
    """
    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT_ID", "GPT-4o-mini"),
        messages=messages,
        temperature=0.7
    )
    return response.choices[0].message.content

# Streamlit UI Setup
st.set_page_config(page_title="Vocab Chatbot", layout="wide")
st.title("📚 English Vocabulary Learning Chatbot")

# Initialize session state for conversation history
if "history" not in st.session_state:
    system_msg = {
        "role": "system",
        "content": (
            "Bạn là trợ lý hữu ích chuyên về học từ vựng tiếng Anh. "
            "Tôi sẽ nhập từ mới, và bạn trả lời bằng tiếng Việt bao gồm:\n"
            "1. Định nghĩa rõ ràng của từ\n"
            "2. Hai câu ví dụ: một câu ngữ cảnh hàng ngày, một câu ngữ cảnh IELTS\n"
            "3. Danh sách từ đồng nghĩa\n"
            "4. Danh sách từ trái nghĩa"
        )
    }
    st.session_state.history = [system_msg]

# Display chat history
for msg in st.session_state.history[1:]:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# User input
user_input = st.chat_input("Nhập từ hoặc hỏi thêm về từ vựng...")
if user_input:
    # Append user message
    st.session_state.history.append({"role": "user", "content": user_input})
    # Get assistant response
    with st.spinner("AI đang suy nghĩ..."):
        reply = fetch_chat_response(st.session_state.history)
    # Append assistant message
    st.session_state.history.append({"role": "assistant", "content": reply})
    # Display assistant reply
    st.chat_message("assistant").write(reply)
