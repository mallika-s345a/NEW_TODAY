from flask import Flask, render_template, request, jsonify

from langchain_groq import ChatGroq

from dotenv import load_dotenv

from weather import get_weather

from firebase_config import db

from geotext import GeoText

import json
import os
import webbrowser

from threading import Timer


load_dotenv()


app = Flask(__name__)


with open("prompt.json", "r") as f:

    prompt_data = json.load(f)

SYSTEM_PROMPT = prompt_data["system_prompt"]


llm = ChatGroq(

    groq_api_key=os.getenv("GROQ_API_KEY"),

    model_name="llama-3.3-70b-versatile"
)


@app.route("/")
def home():

    return render_template("index.html")

# CHAT ROUTE
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]

    lower_message = user_message.lower()

    # DETECT CITY
    places = GeoText(user_message)

    detected_city = None

    if places.cities:

        detected_city = places.cities[0]

    # CHECK IF FASHION RELATED
    fashion_keywords = [

        "outfit",
        "dress",
        "fashion",
        "wear",
        "style",
        "look",
        "kurta",
        "jeans",
        "shirt",
        "wedding"
    ]

    is_fashion_prompt = any(
        word in lower_message
        for word in fashion_keywords
    )

    # WEATHER ONLY IF:
    # CITY + FASHION BOTH PRESENT

    weather = None

    if detected_city and is_fashion_prompt:

        weather = get_weather(detected_city)

    # SMART PROMPT
    final_prompt = f"""

{SYSTEM_PROMPT}

User Message:
{user_message}

Detected City:
{detected_city}

Weather:
{weather}

Instructions:

1. If user says hello, hi, hey:
reply normally in a friendly way.

2. If the prompt is NOT related to fashion, outfit, styling, clothes, footwear, accessories, colors, wedding wear, traditional wear, or dressing:
reply ONLY with:

"This chatbot is only for fashion and outfit suggestions."

3. If user asks fashion question WITHOUT city:
give simple outfit suggestion only.

4. If user asks fashion question WITH city:
give weather-based outfit suggestion.

5. Do NOT mention weather if city is missing.

6. Keep output short and clean.

7. Output must be line by line.

Fashion format:

👕 Outfit:
(simple outfit)

🎨 Colors:
(simple colors)

👟 Footwear:
(simple footwear)

⭐ Rating:
(out of 10)

💡 Tip:
(one short tip)

Weather format ONLY if city exists:

🌤 Weather:
(show weather)

Rules:
- Maximum 6 points
- No paragraphs
- Use Indian fashion
- Clean formatting
"""
    # AI RESPONSE
    response = llm.invoke(final_prompt)

    # STORE ONLY IMPORTANT DATA
    chat_data = {

        "question": user_message,

        "answer": response.content
    }

    # STORE CITY ONLY IF EXISTS
    if detected_city:

        chat_data["city"] = detected_city

    # STORE WEATHER ONLY IF EXISTS
    if weather:

        chat_data["weather"] = weather

    # SAVE TO FIREBASE
    db.child("fashion_chats").push(chat_data)

    # SEND RESPONSE
    return jsonify({

        "reply": response.content
    })

# AUTO OPEN BROWSER
def open_browser():

    webbrowser.open_new("http://127.0.0.1:5000")

# RUN APP
if __name__ == "__main__":

    Timer(1, open_browser).start()

    app.run(debug=True)