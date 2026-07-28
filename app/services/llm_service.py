"""
OpenAI service for ticket classification.

This module is responsible for:
- Connecting to the OpenAI API
- Sending prompts
- Receiving structured JSON responses
- Handling API errors gracefully
"""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from app.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

# Load environment variables
load_dotenv()

# Read API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found. Please add it to your .env file."
    )

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)


def classify_email(email_id: str, title: str, body: str) -> dict:
    """
    Classifies an email using OpenAI.

    Args:
        email_id: Unique email identifier
        title: Email subject
        body: Email content

    Returns:
        Dictionary containing:
        {
            "category": "...",
            "confidence": 0.95
        }
    """

    user_prompt = USER_PROMPT_TEMPLATE.format(
        email_id=email_id,
        title=title,
        body=body,
    )

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            temperature=0,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

        result = json.loads(
            response.choices[0].message.content
        )

        return result

    except Exception as e:
        raise RuntimeError(
            f"OpenAI classification failed: {str(e)}"
        )