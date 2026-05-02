import re

# List of keywords that trigger the medical disclaimer
MEDICAL_KEYWORDS = [
    "medicine", "prescription", "symptom", "treatment", "diagnosis", 
    "doctor", "health", "illness", "pain", "medication", "dosage", 
    "therapy", "clinic", "hospital", "emergency", "fever", "cough"
]

def sanitize_input(text):
    """
    Removes potential harmful characters or excessive whitespace.
    """
    if not text:
        return ""
    # Remove characters that aren't alphanumeric or standard punctuation
    # This is a basic filter; adjust based on needs.
    text = re.sub(r'[^\w\s.,?!]', '', text)
    return text.strip()

def validate_input(text, max_length=500):
    """
    Validates that the input is not empty and within length limits.
    Returns (bool, str): (IsValid, ErrorMessage)
    """
    if not text or not text.strip():
        return False, "Input cannot be empty."
    
    if len(text) > max_length:
        return False, f"Input exceeds maximum length of {max_length} characters."
    
    return True, ""

def is_medical_query(text):
    """
    Checks if the user text contains medical keywords.
    """
    if not text:
        return False
    
    lower_text = text.lower()
    return any(keyword in lower_text for keyword in MEDICAL_KEYWORDS)

def add_medical_disclaimer(response_text):
    """
    Appends a standard disclaimer to the AI response.
    """
    disclaimer = (
        "\n\nDisclaimer: I am an AI assistant. This is not medical advice. "
        "Please consult a qualified healthcare professional for personal medical concerns."
    )
    return response_text + disclaimer

def filter_response(text):
    """
    Optional: Filter out specific forbidden phrases from AI output.
    """
    # Placeholder for future content moderation
    return text