import streamlit as st

def show_sidebar():
    st.sidebar.title("🚀 Learning Workspace")
    
    st.sidebar.markdown("---")
    
    st.sidebar.markdown("### 📌 Features")
    st.sidebar.success("✔ Summarize Text")
    st.sidebar.info("✔ Generate Quiz")
    st.sidebar.warning("✔ Upload PDF")
    st.sidebar.success("✔ AI Tutor")
    
    st.sidebar.markdown("---")