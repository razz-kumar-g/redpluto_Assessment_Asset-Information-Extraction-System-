# Asset Information Extraction System

A minimal Python-based pipeline that extracts structured metadata for industrial assets using web search and a language model. Designed for asset verification and classification.

## Features

- Accepts input via:
  - Static JSON file (`input.json`)
  - Interactive prompt
  - Full JSON string via CLI
- Performs web search using Bing API
- Uses GPT-4 to extract structured product metadata
- Implements retry logic and fallback mechanism
- Logs pipeline activity for debugging

## Input Options

### Static JSON (`input.json`)
```json
{
  "model_number": "MRN85HD",
  "asset_classification_name": "Generator (Marine)",
  "manufacturer": "",
  "asset_classification_guid2": ""
}