import openai
from config import OPENAI_API_KEY, OPENAI_MODEL

# Set API key for OpenAI
openai.api_key = OPENAI_API_KEY

def query_llm(input_data, context):
    # Create prompt with asset details and search context
    prompt = f"""
Model Number: {input_data['model_number']}
Asset Classification: {input_data['asset_classification_name']}
Context:
{context}

Return a JSON object with:
- asset_classification
- manufacturer
- model_number
- product_line
- summary
"""

    try:
        # Send prompt to GPT-4 and get response
        response = openai.ChatCompletion.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        # Return the content of the response
        return response['choices'][0]['message']['content']
    except Exception as e:
        print(f"[ERROR] LLM query failed: {e}")
        return "{}"