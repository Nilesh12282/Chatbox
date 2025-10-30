from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv
import os

app = Flask(__name__)

# Load API key from .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize the Gemini client
genai_client = genai.Client(api_key=api_key)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_response():
    data = request.get_json()
    user_input = data.get("userInput")

    if not user_input:
        return jsonify({"response": "Please type something."})

    try:
        response = genai_client.models.generate_content(
            model="gemini-2.0-flash",
            contents=user_input
        )
        bot_reply = response.text
    except Exception as e:
        bot_reply = f"Error: {e}"

    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    load_dotenv()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
