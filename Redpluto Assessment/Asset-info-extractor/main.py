# Import required modules from the project
import argparse
import json
from input_handler import load_input
from web_search import search_web
from llm_client import query_llm
from response_parser import parse_response, is_complete
from fallback import get_fallback_response
from logger import log

# Maximum number of retries for incomplete LLM responses
MAX_RETRIES = 5

def run_pipeline(mode=None, json_input=None):
    # Load input data based on mode or JSON string
    input_data = load_input(mode=mode, json_input=json_input)
    log(f"Received input: {input_data}")

    # Perform web search using input data
    search_results = search_web(input_data)
    retries = 0

    # Retry loop to handle incomplete LLM responses
    while retries < MAX_RETRIES:
        # Query the LLM with search context
        llm_output = query_llm(input_data, search_results)

        # Parse the LLM output into structured JSON
        parsed = parse_response(llm_output)

        # Check if all required fields are present
        if is_complete(parsed):
            log(f"Successful extraction after {retries} retries")
            return parsed

        # If incomplete, increment retry counter and log
        retries += 1
        log(f"Retry {retries}: Incomplete response")

    # If retries exhausted, return fallback response
    log("Fallback triggered due to incomplete response")
    return get_fallback_response(input_data)

# Entry point for CLI execution
if __name__ == "__main__":
    # Parse command-line arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["static", "interactive"], help="Input mode")
    parser.add_argument("--json", help="Full input JSON string")

    args = parser.parse_args()

   