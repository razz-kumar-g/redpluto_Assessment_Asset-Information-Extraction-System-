import requests
from config import BING_API_KEY, BING_ENDPOINT

def search_web(input_data):
    # Build search query using model number and classification
    query = f"{input_data['model_number']} {input_data['asset_classification_name']}"

    # Set headers for Bing API
    headers = {"Ocp-Apim-Subscription-Key": BING_API_KEY}
    params = {"q": query, "count": 5}

    try:
        # Make request to Bing Search API
        response = requests.get(BING_ENDPOINT, headers=headers, params=params)
        response.raise_for_status()

        # Parse JSON response
        results = response.json()

        # Extract snippets from search results
        snippets = [item.get("snippet", "") for item in results.get("webPages", {}).get("value", [])]

        # Combine snippets into a single context string
        return "\n".join(snippets)
    except Exception as e:
        print(f"[ERROR] Bing search failed: {e}")
        return ""