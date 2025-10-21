def create_extraction_prompt(json_schema, raw_text):
    prompt = f"""
    You are a technical expert in purchase order invoices.
    Extract all possible invoice fields (20–30 fields) from the following OCR text.
    Please respond ONLY with valid JSON, no markdown, no explanations.

    Rules:
    1. Return output in strict JSON.
    2. Include UTC date fields.
    3. Tables should be arrays of line items.

    Schema: 
    {json_schema}

    Text:
    {raw_text}
    """
    
    return prompt