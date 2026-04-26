# lead_classifier.py

def classify_lead(budget, urgency, message):
    message = message.lower()

    urgent_words = ["urgent", "immediate", "need now", "ready"]

    if budget > 5000 and urgency.lower() == "immediate":
        return "Hot"

    elif 1000 <= budget <= 5000:
        return "Warm"

    else:
        for word in urgent_words:
            if word in message:
                return "Hot"

        return "Cold"