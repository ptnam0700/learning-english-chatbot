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

# Language selector
lang = st.selectbox(
    "Chọn ngôn ngữ đầu ra / Select output language:",
    ["Vietnamese", "English"]
)

# Initialize session state for conversation history with dynamic system message
if "history" not in st.session_state:
    if lang == "Vietnamese":
        system_content = (
            "Bạn là trợ lý hữu ích chuyên về học từ vựng tiếng Anh. "
            "Mỗi khi tôi nhập một từ, bạn hãy trả lời bằng ngôn ngữ đã chọn và bao gồm các thông tin sau: \n"
            "- Word: từ gốc; \n"
            "- Level: trình độ (A1, A2, B1, B2, C1,...); \n"
            "- Frequency: mức độ phổ biến (High/Medium/Low); \n"
            "- Part of Speech: loại từ (danh từ, động từ,...); \n"
            "- Definition: định nghĩa ngắn gọn; \n"
            "- Example Sentences: hai câu ví dụ — một câu ngữ cảnh hàng ngày, một câu ngữ cảnh IELTS; \n"
            "- Related Collocations/Phrasal Verbs: liệt kê collocation hoặc phrasal verb liên quan nếu có; \n"
            "- Synonyms: danh sách từ đồng nghĩa; \n"
            "- Antonyms: danh sách từ trái nghĩa."
        )
    else:
        system_content = (
            "You are a helpful assistant specialized in English vocabulary learning. "
            "Whenever I input a word, please respond in the chosen language and include the following information: \n"
            "- Word: the base form of the word; \n"
            "- Level: proficiency level (A1, A2, B1, B2, C1,...); \n"
            "- Frequency: popularity level (High/Medium/Low); \n"
            "- Part of Speech: part of speech (noun, verb,...); \n"
            "- Definition: a concise definition; \n"
            "- Example Sentences: two example sentences — one in daily context, one in IELTS context; \n"
            "- Related Collocations/Phrasal Verbs: list any related collocations or phrasal verbs; \n"
            "- Synonyms: list of synonyms; \n"
            "- Antonyms: list of antonyms."
        )
    st.session_state.history = [{"role": "system", "content": system_content}]

# Display chat history
for msg in st.session_state.history[1:]:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])

# User input
user_input = st.chat_input("Nhập từ hoặc hỏi thêm về từ vựng... / Enter word or ask for more...")
if user_input:
    # Append user message
    st.session_state.history.append({"role": "user", "content": user_input})
    # Get assistant response
    with st.spinner("AI đang suy nghĩ... / AI is thinking..."):
        reply = fetch_chat_response(st.session_state.history)
    # Append assistant message
    st.session_state.history.append({"role": "assistant", "content": reply})
    # Display assistant reply
    st.chat_message("assistant").write(reply)
