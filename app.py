# app.py

from lead_classifier import classify_lead
from prompts import classification_prompt, response_prompt

lead_data = {
    "name": "Rahul Sharma",
    "company": "GrowthX Digital",
    "service_needed": "Sales Funnel Automation",
    "budget": 7000,
    "urgency": "Immediate",
    "message": "We need a funnel setup urgently for lead generation campaigns."
}

lead_score = classify_lead(
    budget=lead_data["budget"],
    urgency=lead_data["urgency"],
    message=lead_data["message"]
)

print("Lead Score:", lead_score)

print("\nClassification Prompt:\n")
print(classification_prompt)

print("\nResponse Generation Prompt:\n")
print(response_prompt)