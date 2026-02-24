import streamlit as st

def show_title():
    st.markdown("""
        <h1 style='text-align: center; color: #6C63FF;'>
        📚 IntelliLearn AI
        </h1>
    """, unsafe_allow_html=True)

    st.markdown("""
        <p style='text-align: center; font-size:18px;'>
        Transform your notes into summaries, quizzes, and intelligent insights.
        </p>
    """, unsafe_allow_html=True)

    st.markdown("---")