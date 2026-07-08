FEEDBACK = {

    "Happy": "😊 Keep smiling! Positivity is contagious.",

    "Sad": "💙 Take a short break and listen to your favorite music.",

    "Angry": "😌 Try deep breathing and stay calm.",

    "Fear": "💪 Stay confident. Focus on one task at a time.",

    "Surprise": "😲 Unexpected moments often create opportunities.",

    "Neutral": "🙂 You look calm and focused.",

    "Disgust": "😐 Refresh yourself and take a small break."
}


def get_feedback(emotion):

    return FEEDBACK.get(
        emotion,
        "Have a great day!"
    )