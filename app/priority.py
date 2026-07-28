"""
Business rules for ticket prioritization.

This module maps a ticket category to:
- Priority
- Assigned Team
- Recommended Action

These rules are deterministic, ensuring consistent behavior
regardless of the LLM provider.
"""

CATEGORY_RULES = {
    "Locker Access Issue": {
        "priority": "High",
        "assigned_team": "Operations",
        "recommended_action": (
            "Verify locker connectivity, reset access permissions if required, "
            "and assist the customer in restoring access."
        ),
    },

    "Locker Damage": {
        "priority": "High",
        "assigned_team": "Maintenance",
        "recommended_action": (
            "Inspect the reported locker, assess the damage, and arrange repair "
            "or replacement as necessary."
        ),
    },

    "Payment & Billing": {
        "priority": "Medium",
        "assigned_team": "Finance",
        "recommended_action": (
            "Review the payment transaction, verify billing records, and resolve "
            "any discrepancies."
        ),
    },

    "Booking Issue": {
        "priority": "Medium",
        "assigned_team": "Operations",
        "recommended_action": (
            "Validate the booking details and assist the customer with booking "
            "creation, modification, or cancellation."
        ),
    },

    "KYC / Verification": {
        "priority": "Medium",
        "assigned_team": "Compliance",
        "recommended_action": (
            "Review the submitted verification documents and complete the KYC "
            "verification process."
        ),
    },

    "Security Concern": {
        "priority": "Critical",
        "assigned_team": "Security Team",
        "recommended_action": (
            "Immediately investigate the reported security concern, secure the "
            "affected resources, and escalate if necessary."
        ),
    },

    "Complaint / Feedback": {
        "priority": "Low",
        "assigned_team": "Customer Support",
        "recommended_action": (
            "Review the customer's feedback, acknowledge the concern, and provide "
            "an appropriate resolution or response."
        ),
    },

    "General Inquiry": {
        "priority": "Low",
        "assigned_team": "Support Desk",
        "recommended_action": (
            "Provide the requested information or direct the customer to the "
            "appropriate support resource."
        ),
    },
}


def get_ticket_metadata(category: str) -> dict:
    """
    Returns priority, assigned team, and recommended action
    for a given ticket category.

    Args:
        category: Predicted ticket category

    Returns:
        Dictionary containing:
        {
            "priority": "...",
            "assigned_team": "...",
            "recommended_action": "..."
        }
    """

    default_metadata = CATEGORY_RULES["General Inquiry"]

    return CATEGORY_RULES.get(category, default_metadata)