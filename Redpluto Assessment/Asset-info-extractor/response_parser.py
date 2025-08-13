import json

def parse_response(llm_output):
    # Try to parse LLM output as JSON
    try:
        return json.loads(llm_output)
    except Exception:
        return {}

def is_complete(parsed):
    # Check if all required fields are present and non-empty
    required_fields = ["asset_classification", "manufacturer", "model_number", "product_line", "summary"]
    return all(parsed.get(field) for field in required_fields)