import pytest
from response_parser import parse_response, is_complete

def test_parse_valid_json():
    # Test parsing of valid JSON string
    llm_output = '{"asset_classification": "Marine Generator", "manufacturer": "Cummins", "model_number": "MRN85HD", "product_line": "Onan", "summary": "Reliable marine generator."}'
    parsed = parse_response(llm_output)
    assert parsed["manufacturer"] == "Cummins"

def test_parse_invalid_json():
    # Test parsing of invalid JSON string
    llm_output = 'not a json'
    parsed = parse_response(llm_output)
    assert parsed == {}

def test_is_complete_true():
    # Test completeness check for valid parsed data
    parsed = {
        "asset_classification": "Marine Generator",
        "manufacturer": "Cummins",
        "model_number": "MRN85HD",
        "product_line": "Onan",
        "summary": "Reliable marine generator."
    }
    assert is_complete(parsed)

def test_is_complete_false():
    # Test completeness check for incomplete data
    parsed = {
        "asset_classification": "Marine Generator",
        "manufacturer": "",
        "model_number": "MRN85HD",
        "product_line": "",
        "summary":