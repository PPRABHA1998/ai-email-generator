
import json
import os
from openai import OpenAI

# Initialize OpenAI client using environment variable
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_email(
    purpose,
    tone,
    recipient,
    email_length,
    template,
    custom_instructions,
    api_key
):

    # 1. Validate API key
    if not api_key:
        api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError("OpenAI API key is missing.")

    # 2. Initialize OpenAI client
    client = OpenAI(api_key=api_key)

    # 3. Email length instructions
    length_instructions = {
        "Short": "Keep the email around 50-75 words.",
        "Medium": "Keep the email around 100-150 words.",
        "Detailed": "Write around 180-250 words."
    }

    selected_length = length_instructions.get(
        email_length,
        length_instructions["Medium"]
    )

    # 4. Create prompt
    prompt = f"""
    You are an expert professional business email writer.

    Generate an email using these details:

    Purpose: {purpose}
    Tone: {tone}
    Recipient: {recipient}
    Template: {template}
    Email Length: {selected_length}
    Additional Instructions: {custom_instructions}

    Rules:
    1. Generate a relevant subject line.
    2. Write a professional email body.
    3. Maintain the selected tone.
    4. Do not invent facts or commitments.

    Return valid JSON in this format:
    {{
        "subject": "Email subject here",
        "body": "Email body here"
    }}
    """

    # 5. Call OpenAI API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert professional email writer."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={"type": "json_object"},
        temperature=0.7
    )

    # 6. Extract response
    result = response.choices[0].message.content

    email_data = json.loads(result)

    if not email_data.get("subject") or not email_data.get("body"):
        raise ValueError("The AI returned an incomplete email.")

    return {
        "subject": email_data["subject"],
        "body": email_data["body"]
    }
