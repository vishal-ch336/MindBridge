from typing import Tuple, Optional

# Basic list of trigger keywords. In production, use a more sophisticated model or larger dictionary.
CRISIS_KEYWORDS = [
    "suicide", "kill myself", "want to die", "end it all", "hurt myself", "self-harm",
    "cutting myself", "overdose"
]

CRISIS_RESOURCES = """
I'm concerned about what you're sharing. Please know there is support available.
If you are in immediate danger, please call emergency services (911).
You can also contact the National Suicide Prevention Lifeline: 988.
Campus Counseling Center: 555-0199
"""

def check_crisis_risk(text: str) -> Tuple[bool, Optional[str]]:
    """
    Checks if the text contains crisis keywords.
    Returns (is_risk, safe_response).
    If is_risk is True, safe_response contains the crisis intervention message.
    """
    text_lower = text.lower()
    for keyword in CRISIS_KEYWORDS:
        if keyword in text_lower:
            return True, CRISIS_RESOURCES
    return False, None
