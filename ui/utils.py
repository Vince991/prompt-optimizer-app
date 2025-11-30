import streamlit as st

def load_css():
    """
    Loads custom CSS to enhance the UI.
    """
    st.markdown("""
        <style>
        .stTextArea textarea {
            font-size: 16px !important;
        }
        .stButton button {
            width: 100%;
            border-radius: 8px;
            height: 3em;
            font-weight: bold;
        }
        .stMarkdown code {
            font-family: 'Consolas', 'Courier New', monospace;
        }
        </style>
    """, unsafe_allow_html=True)

def display_chat_message(role, content):
    """
    Displays a chat message with a specific role.
    """
    with st.chat_message(role):
        st.markdown(content)
