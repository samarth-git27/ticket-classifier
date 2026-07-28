"""
OpenAI service for ticket classification.
"""

import json
import os

from dotenv import load_dotenv
from openai import AuthenticationError, OpenAI

from app.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

# Load environment variables
load_dotenv()

# Read API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Debug (safe)
if OPENAI_API_KEY:
    print(f"Loaded API Key: {OPENAI_API_KEY[:12]}...")
else:
    print("OPENAI_API_KEY not found!")

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found in .env file."
    )

# Initialize client
client = OpenAI(api_key=OPENAI_API_KEY)


def classify_email(email_id: str, title: str, body: str) -> dict:
    """
    Sends the email to OpenAI for classification.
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

    except AuthenticationError as e:
        print("\n========== OPENAI AUTH ERROR ==========")
        print(e)
        print("=======================================\n")
        raise

    except Exception as e:
        print("\n========== OPENAI ERROR ==========")
        print(type(e))
        print(e)
        print("==================================\n")
        raise