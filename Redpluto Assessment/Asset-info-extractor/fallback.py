def get_fallback_response(input_data):
    # Return default fallback response if LLM fails
    return {
        "asset_classification": "Generator Emissions/UREA/DPF Systems",
        "model_number": input_data["model_number"],
        "manufacturer": "",
        "product_line": "",
        "summary": ""
    }