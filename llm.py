# AI parsing (OpenAI structured output)
import os
import json
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path

# Always load .env from project root
dotenv_path = Path(__file__).resolve().parent / ".env"
if dotenv_path.exists():
    load_dotenv(dotenv_path=dotenv_path)
else:
    load_dotenv()  # fallback

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ No OPENAI_API_KEY found. Please check your .env file.")

client = OpenAI(api_key=api_key)

# JSON schema for invoice fields
invoice_schema = {
    "type": "object",
    "properties": {
        "invoice_number": {"type": "string"},
        "invoice_date": {"type": "string"},
        "vendor": {"type": "string"},
        "subtotal": {"type": "string"},
        "tax": {"type": "string"},
        "total": {"type": "string"},
        "currency": {"type": "string"},
        "line_items": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "description": {"type": "string"},
                    "quantity": {"type": "string"},
                    "unit_price": {"type": "string"},
                    "line_total": {"type": "string"},
                },
                "required": ["description", "quantity", "unit_price", "line_total"],
                "additionalProperties": False
            }
        }
    },
    # Required must include ALL properties
    "required": [
        "invoice_number",
        "invoice_date",
        "vendor",
        "subtotal",
        "tax",
        "total",
        "currency",
        "line_items"
    ],
    "additionalProperties": False
}



def extract_fields_with_llm(text: str) -> dict:
    """
    Send raw PDF text to OpenAI and return structured invoice fields.
    """
    prompt = f"""
    Extract key invoice fields from the following text.
    If a field is missing, return null.

    TEXT:
    {text[:12000]}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",   # you can also try gpt-4o or gpt-3.5
        messages=[{"role": "user", "content": prompt}],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "InvoiceFields",
                "schema": invoice_schema,
                "strict": True
            }
        },
        temperature=0
    )

    result = response.choices[0].message.content
    return json.loads(result)
