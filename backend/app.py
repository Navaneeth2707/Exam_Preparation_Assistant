from flask import Flask, request, jsonify
from google import generativeai as genai
from dotenv import load_dotenv
import os
import re

# Load environment variables
load_dotenv()

# Configure Google Generative AI
genai.configure(api_key=os.getenv("API_KEY"))

app = Flask(__name__)

generated_text = ""

def clean_text(text):
    # Remove unwanted characters similar to your JS cleanup
    text = re.sub(r"[*#`\"]", "", text)
    return text

def run(user_prompt):
    global generated_text
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(user_prompt)
        generated_text = clean_text(response.text)
    except Exception as e:
        print(f"Error generating content: {e}")
        generated_text = "Error generating content"

@app.route("/", methods=["POST"])
def generate():
    data = request.get_json().get("data")
    if not data:
        return "Data is required", 400

    try:
        run(data)
        return jsonify({"message": "Data received and processed successfully"}), 200
    except Exception as e:
        print("An error occurred:", e)
        return "An internal server error occurred", 500

@app.route("/", methods=["GET"])
def get_generated():
    return jsonify({"data": generated_text})

if __name__ == "__main__":
    app.run(port=5000)
