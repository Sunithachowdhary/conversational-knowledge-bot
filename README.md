# Conversational Knowledge Bot

A conversational AI application built using the **Groq Large Language Model (LLM)**.  
This bot answers questions based on predefined knowledge while maintaining conversation context.

The project demonstrates the fundamentals of **Generative AI**, **LLM-based chat systems**, and **prompt-driven interactions**.

---

## Features

- Knowledge-based question answering
- Maintains conversation context (memory)
- Fast inference using Groq LLM
- Simple command-line interface
- Easy to understand and extend

---

## Technology Stack

- Python 3.10 or higher
- Groq API
- Large Language Model: `llama-3.1-8b-instant`

---

## Project Structure

conversational-knowledge-bot/
│
├── bot.py # Main application file
└── README.md # Project documentation


---

## Setup Instructions

### Step 1: Clone the Repository

git clone https://github.com/Sunithachow/conversational-knowledge-bot.git
cd conversational-knowledge-bot

### Step 2: Create a Virtual Environment (Recommended)

python -m venv venv
venv\Scripts\activate   # Windows


### Step 3: Install Dependencies

pip install groq

### Step 4: Configure Groq API Key

Open bot.py and replace the placeholder with your Groq API key:
client = Groq(api_key="YOUR_GROQ_API_KEY")

Get your API key from:
https://console.groq.com

### Step 5: How to Run the Application

python bot.py

-Type your questions in the terminal
-Type exit to stop the program

## Example Knowledge Used

Soulpage IT Solutions focuses on Generative AI, LangChain, and AI agents

The company hires:

Data Scientists
AI Engineers
Software Developers

## Future Enhancements

Support for document upload (PDF or text files)
Web-based interface using Flask or Streamlit
Integration with vector databases for advanced retrieval
Secure API key handling using environment variables

## Author

Sunitha Chowdhary
Engineering | Generative AI Enthusiast
















