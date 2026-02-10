"""Tea matching engine — maps demographic + personality answers to a tea type."""

TEA_PROFILES = {
    "Earl Grey": {
        "tagline": "The Refined Classic",
        "description": (
            "Sophisticated and timeless, just like you. Earl Grey's bergamot "
            "brightness mirrors your balanced, cultured approach to life."
        ),
        "emoji": "\u2615",
        "color": "#6B5B95",
    },
    "Matcha": {
        "tagline": "The Energized Visionary",
        "description": (
            "You thrive on focus and vitality. Matcha's sustained energy and "
            "vibrant green spirit match your driven, health-conscious nature."
        ),
        "emoji": "\ud83c\udf75",
        "color": "#88B04B",
    },
    "Chamomile": {
        "tagline": "The Gentle Soul",
        "description": (
            "Calm, nurturing, and wise beyond your years. Chamomile's golden "
            "warmth reflects your peaceful, grounding presence."
        ),
        "emoji": "\ud83c\udf3c",
        "color": "#F7CAC9",
    },
    "Chai": {
        "tagline": "The Spirited Connector",
        "description": (
            "Bold, warm, and impossible to ignore. Chai's rich blend of spices "
            "captures your social energy and love of bringing people together."
        ),
        "emoji": "\ud83e\uddc1",
        "color": "#DD4124",
    },
    "Green Tea": {
        "tagline": "The Mindful Balance-Seeker",
        "description": (
            "You find harmony in simplicity. Green tea's clean, refreshing "
            "character mirrors your thoughtful and centered approach."
        ),
        "emoji": "\ud83c\udf3f",
        "color": "#009473",
    },
    "Jasmine Tea": {
        "tagline": "The Creative Dreamer",
        "description": (
            "Artistic and intuitive, you see beauty everywhere. Jasmine tea's "
            "delicate floral aroma matches your imaginative spirit."
        ),
        "emoji": "\ud83c\udf38",
        "color": "#F0A1BF",
    },
    "Peppermint Tea": {
        "tagline": "The Sharp Trailblazer",
        "description": (
            "Clear-headed and refreshingly direct. Peppermint's crisp, cool "
            "kick reflects your no-nonsense drive to get things done."
        ),
        "emoji": "\ud83c\udf3f",
        "color": "#45B8AC",
    },
    "Oolong": {
        "tagline": "The Curious Explorer",
        "description": (
            "Complex, layered, and full of surprises. Oolong's depth and range "
            "mirror your adventurous, ever-evolving nature."
        ),
        "emoji": "\ud83c\udf0d",
        "color": "#B565A7",
    },
    "Rooibos": {
        "tagline": "The Grounded Original",
        "description": (
            "Earthy, caffeine-free, and completely unique. Rooibos reflects "
            "your down-to-earth warmth and independent streak."
        ),
        "emoji": "\ud83c\udf42",
        "color": "#D65F2A",
    },
    "English Breakfast": {
        "tagline": "The Dependable Powerhouse",
        "description": (
            "Strong, reliable, and ready for anything. English Breakfast's "
            "robust character matches your get-it-done attitude."
        ),
        "emoji": "\ud83d\udcaa",
        "color": "#8B4513",
    },
}

# Scoring weights: each answer adds points toward specific teas.
# Keys are (question_name, answer_value) tuples.
SCORING_MAP = {
    # --- Morning routine ---
    ("morning", "energetic"): {"Matcha": 3, "English Breakfast": 2, "Chai": 1},
    ("morning", "slow"): {"Chamomile": 3, "Rooibos": 2, "Green Tea": 1},
    ("morning", "coffee_first"): {"English Breakfast": 3, "Chai": 2, "Earl Grey": 1},
    ("morning", "varies"): {"Oolong": 3, "Jasmine Tea": 1, "Green Tea": 1},
    # --- Flavor profile ---
    ("flavor", "sweet"): {"Chamomile": 2, "Jasmine Tea": 2, "Rooibos": 1},
    ("flavor", "bitter"): {"Matcha": 2, "Green Tea": 2, "English Breakfast": 1},
    ("flavor", "earthy"): {"Rooibos": 3, "Oolong": 2},
    ("flavor", "floral"): {"Jasmine Tea": 3, "Earl Grey": 2},
    ("flavor", "spicy"): {"Chai": 3, "English Breakfast": 1, "Peppermint Tea": 1},
    # --- Caffeine preference ---
    ("caffeine", "high"): {"English Breakfast": 3, "Matcha": 2, "Chai": 1},
    ("caffeine", "moderate"): {"Green Tea": 2, "Earl Grey": 2, "Oolong": 2},
    ("caffeine", "low"): {"Jasmine Tea": 2, "Oolong": 1, "Chamomile": 1},
    ("caffeine", "none"): {"Chamomile": 3, "Rooibos": 3, "Peppermint Tea": 2},
    # --- Stress level ---
    ("stress", "low"): {"Green Tea": 2, "Jasmine Tea": 1, "Earl Grey": 1},
    ("stress", "moderate"): {"Oolong": 2, "Chai": 1, "Earl Grey": 1},
    ("stress", "high"): {"Chamomile": 3, "Peppermint Tea": 2, "Rooibos": 1},
    # --- Favorite season ---
    ("season", "spring"): {"Jasmine Tea": 2, "Green Tea": 2},
    ("season", "summer"): {"Peppermint Tea": 2, "Green Tea": 1, "Matcha": 1},
    ("season", "autumn"): {"Chai": 3, "Rooibos": 2, "Oolong": 1},
    ("season", "winter"): {"English Breakfast": 2, "Chai": 2, "Earl Grey": 1},
    # --- Social preference ---
    ("social", "introvert"): {"Chamomile": 2, "Green Tea": 2, "Jasmine Tea": 1},
    ("social", "extrovert"): {"Chai": 3, "English Breakfast": 1, "Matcha": 1},
    ("social", "ambivert"): {"Earl Grey": 2, "Oolong": 2, "Peppermint Tea": 1},
    # --- Age range ---
    ("age_range", "under_18"): {"Chamomile": 1, "Peppermint Tea": 1, "Rooibos": 1},
    ("age_range", "18_24"): {"Matcha": 2, "Chai": 1},
    ("age_range", "25_34"): {"Earl Grey": 1, "Green Tea": 1, "Oolong": 1},
    ("age_range", "35_44"): {"Oolong": 2, "English Breakfast": 1},
    ("age_range", "45_54"): {"Earl Grey": 2, "English Breakfast": 1},
    ("age_range", "55_plus"): {"Chamomile": 2, "Rooibos": 1, "English Breakfast": 1},
    # --- Occupation sector ---
    ("occupation", "tech"): {"Matcha": 2, "Peppermint Tea": 1},
    ("occupation", "creative"): {"Jasmine Tea": 2, "Oolong": 1},
    ("occupation", "healthcare"): {"Chamomile": 2, "Green Tea": 1},
    ("occupation", "education"): {"Earl Grey": 2, "Green Tea": 1},
    ("occupation", "business"): {"English Breakfast": 2, "Chai": 1},
    ("occupation", "trades"): {"English Breakfast": 2, "Rooibos": 1},
    ("occupation", "student"): {"Matcha": 1, "Chai": 1, "Peppermint Tea": 1},
    ("occupation", "other"): {"Oolong": 1, "Green Tea": 1},
}


def match_tea(answers: dict) -> dict:
    """Score answers against tea profiles and return the best match.

    Parameters
    ----------
    answers : dict
        Mapping of question name to selected answer value, e.g.
        {"morning": "energetic", "flavor": "spicy", ...}

    Returns
    -------
    dict
        The winning tea profile dict with an added "name" key.
    """
    scores: dict[str, int] = {tea: 0 for tea in TEA_PROFILES}

    for question, answer in answers.items():
        key = (question, answer)
        if key in SCORING_MAP:
            for tea, points in SCORING_MAP[key].items():
                scores[tea] += points

    best_tea = max(scores, key=scores.get)
    result = dict(TEA_PROFILES[best_tea])
    result["name"] = best_tea
    return result
