# ==========================================================
# File Name : app.py
# Project   : Flask Chatbot
# Purpose   : Create a basic Flask web application
# ==========================================================

# Import Flask and render_template
from flask import Flask, render_template, request, jsonify
# Load Environment Variables
from dotenv import load_dotenv

# Access Environment Variables
import os

# Groq Client
from groq import Groq
# Create Flask application object

app = Flask(__name__)

# ----------------------------------------------------------
# Load Environment Variables
# ----------------------------------------------------------

load_dotenv()

# ----------------------------------------------------------
# Read Groq API Key
# ----------------------------------------------------------

groq_api_key = os.getenv("GROQ_API_KEY")

# ----------------------------------------------------------
# Create Groq Client
# ----------------------------------------------------------

client = Groq(
    api_key=groq_api_key
)
# ----------------------------------------------------------
# Home Route
# ----------------------------------------------------------
@app.route("/")
def home():

    # Load index.html page
    return render_template("index.html")

    # ----------------------------------------------------------
# Chat Route
# ----------------------------------------------------------
@app.route("/chat", methods=["POST"])
def chat():

    # Receive JSON data from JavaScript
    data = request.get_json()

    # Extract user message
    user_message = data.get("message")

    # ----------------------------------------------------------
    # Send User Message To Groq
    # ----------------------------------------------------------
    chat_completion = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    # ----------------------------------------------------------
    # Extract AI Response
    # ----------------------------------------------------------
    response = chat_completion.choices[0].message.content

    # ----------------------------------------------------------
    # Return JSON Response
    # ----------------------------------------------------------
    return jsonify(
        {
            "response": response
        }
    )

if __name__ == "__main__":

    # Start Flask server
    app.run(debug=True)