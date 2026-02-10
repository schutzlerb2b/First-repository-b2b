"""Flask application — Tea Personality Quiz."""

import os
import logging

from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

from tea_matcher import match_tea
from sheets import append_submission

load_dotenv()

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-me")

# The questions driving the quiz, in order.
QUESTIONS = [
    {
        "name": "name",
        "label": "What's your name?",
        "type": "text",
        "placeholder": "Enter your name",
    },
    {
        "name": "age_range",
        "label": "What's your age range?",
        "type": "select",
        "options": [
            ("under_18", "Under 18"),
            ("18_24", "18 – 24"),
            ("25_34", "25 – 34"),
            ("35_44", "35 – 44"),
            ("45_54", "45 – 54"),
            ("55_plus", "55+"),
        ],
    },
    {
        "name": "location",
        "label": "Where are you located?",
        "type": "text",
        "placeholder": "City, Country",
    },
    {
        "name": "occupation",
        "label": "What sector do you work in?",
        "type": "select",
        "options": [
            ("tech", "Tech / IT"),
            ("creative", "Creative / Arts"),
            ("healthcare", "Healthcare"),
            ("education", "Education"),
            ("business", "Business / Finance"),
            ("trades", "Trades / Manual"),
            ("student", "Student"),
            ("other", "Other"),
        ],
    },
    {
        "name": "morning",
        "label": "How do you start your morning?",
        "type": "select",
        "options": [
            ("energetic", "Up and at 'em!"),
            ("slow", "Slow and steady"),
            ("coffee_first", "Coffee first, talk later"),
            ("varies", "It depends on the day"),
        ],
    },
    {
        "name": "flavor",
        "label": "Pick your preferred flavor profile:",
        "type": "select",
        "options": [
            ("sweet", "Sweet"),
            ("bitter", "Bitter"),
            ("earthy", "Earthy"),
            ("floral", "Floral"),
            ("spicy", "Spicy"),
        ],
    },
    {
        "name": "caffeine",
        "label": "What's your caffeine preference?",
        "type": "select",
        "options": [
            ("high", "Give me all the caffeine"),
            ("moderate", "A gentle boost"),
            ("low", "Just a hint"),
            ("none", "Caffeine-free, please"),
        ],
    },
    {
        "name": "stress",
        "label": "How would you rate your current stress level?",
        "type": "select",
        "options": [
            ("low", "Pretty chill"),
            ("moderate", "Manageable"),
            ("high", "Through the roof"),
        ],
    },
    {
        "name": "season",
        "label": "What's your favorite season?",
        "type": "select",
        "options": [
            ("spring", "Spring"),
            ("summer", "Summer"),
            ("autumn", "Autumn"),
            ("winter", "Winter"),
        ],
    },
    {
        "name": "social",
        "label": "How would you describe yourself socially?",
        "type": "select",
        "options": [
            ("introvert", "Introvert — recharge alone"),
            ("extrovert", "Extrovert — energized by people"),
            ("ambivert", "Ambivert — a bit of both"),
        ],
    },
]


@app.route("/")
def index():
    return render_template("index.html", questions=QUESTIONS)


@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json(force=True)

    # Separate non-scoring fields from scoring fields.
    scoring_fields = {
        "age_range", "occupation", "morning", "flavor",
        "caffeine", "stress", "season", "social",
    }
    scoring_answers = {k: v for k, v in data.items() if k in scoring_fields}
    tea = match_tea(scoring_answers)

    # Store everything in Google Sheets (best-effort).
    append_submission(data, tea["name"])

    return jsonify(tea)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
