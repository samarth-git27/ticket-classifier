"""
Business logic for ticket classification.

This module:
- Calls the OpenAI service
- Validates the response
- Normalizes the category
- Returns structured classification data
"""

from app.services.llm_service import classify_email

# Allowed categories
VALID_CATEGORIES = {
    "Locker Access Issue",
    "Locker Damage",
    "Payment & Billing",
    "Booking Issue",
    "KYC / Verification",
    "Security Concern",
    "Complaint / Feedback",
    "General Inquiry",
}


def classify_ticket(email_id: str, title: str, body: str) -> dict:
    """
    Classifies a customer support email.

    Args:
        email_id: Unique email identifier
        title: Email subject
        body: Email body

    Returns:
        {
            "category": "...",
            "confidence": 0.97
        }
    """

    result = classify_email(
        email_id=email_id,
        title=title,
        body=body
    )

    category = result.get("category", "").strip()
    confidence = float(result.get("confidence", 0))

    # Validate category
    if category not in VALID_CATEGORIES:
        category = "General Inquiry"

    # Clamp confidence between 0 and 1
    confidence = max(0.0, min(confidence, 1.0))

    return {
        "category": category,
        "confidence": round(confidence, 2)
    }