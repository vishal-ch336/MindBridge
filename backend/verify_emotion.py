
from app.services.emotional_detector import analyze_text_sentiment
import logging

logging.basicConfig(level=logging.INFO)

test_phrases = [
    "I am feeling so happy and excited about my new job!",
    "I am really worried about the future and feel anxious.",
    "This is just a normal day, nothing special.",
    "I'm devastated by the news."
]

print("--- Testing Emotion Detection ---")
print("(This might take a minute to download the model on first run)")

for phrase in test_phrases:
    result = analyze_text_sentiment(phrase)
    print(f"\nText: {phrase}")
    print(f"VADER Compound: {result['compound']}")
    print(f"Primary Emotion: {result['primary_emotion']}")

print("\n--- Test Complete ---")
