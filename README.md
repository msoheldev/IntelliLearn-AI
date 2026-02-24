# IntelliLearn - AI

An AI-powered study assistant built with Streamlit and Python.  
It helps students study more effectively by summarizing notes, generating quizzes, and providing interactive chatbot support.

## Features
📄 Summarize Text – Condense study material into clear, concise notes
📝 Generate Quiz – Automatically create practice questions from uploaded content
📂 Upload PDF – Import study notes (up to 200MB) for AI processing 
💬 Study Chat – Interactive Q&A with your AI learning companion
🎨 Modern UI with sidebar navigation for a clean, professional look

# Project Structure
main.py → Entry point for the Streamlit app. 
components → Layout and sidebar modules. 
utils → Helper functions (e.g., file handling). 
requirements.txt → Dependencies

## Installation
Clone the repo and install dependencies:
```bash
git clone https://github.com/yourusername/IntelliLearn-AI.git
cd IntelliLearn-AI
pip install -r requirements.txt

# Run the app with
streamlit run main.py