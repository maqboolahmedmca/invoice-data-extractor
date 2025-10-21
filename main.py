
import json

import pdf_data_extractor
import image_data_extractor
import os
from dotenv import load_dotenv
import prompt_creator
import openai_api
import local_llms_api

load_dotenv()
open_ai_models = os.environ.get("OPEN_AI_MODELS").split(",")
local_llm_models = os.environ.get("LOCAL_LLM_MODELS").split(",")

invoice_paths = ["./input/po3.png"]

def main():
    print("Invoice Data Extractor")
    schema = json.load(open("./input/invoice_schema.json"))
    json_schema = json.dumps(schema, indent=2)

    for file_path in invoice_paths:
        print(f"Processing: {file_path}")

        # Step 1: Extract text using OCR
        if file_path.endswith(".pdf"):
            raw_text = pdf_data_extractor.extract_text(file_path)
        else:
            raw_text = image_data_extractor.extract_text(file_path)

        if raw_text.strip() == "":
            print("No text extracted from the document.")
            continue

        prompt_text = prompt_creator.create_extraction_prompt(json_schema, raw_text)
        
        # Step 2: LLM structured extraction through OpenAI API
        for model in open_ai_models:
            print(f"Using OpenAI model: {model}")
            invoice_json = openai_api.generate_invoice_json_from_openai(model, prompt_text)
            filename=f"{os.path.basename(file_path)}.{model}.json"
            filename=filename.replace("/", "_").replace(" ", "_")
            write_to_json_file(invoice_json, "output", filename)

        # Step 3: LLM structured extraction through Local LLMs API
        token = local_llms_api.get_local_llm_token()
        for model in local_llm_models:
            print(f"Using Local LLM model: {model}")
            invoice_json = local_llms_api.generate_invoice_json_from_local_llm(model, prompt_text, token)
            filename=f"{os.path.basename(file_path)}.{model}.json"
            filename=filename.replace("/", "_").replace(" ", "_")
            write_to_json_file(invoice_json, "output", filename)

def write_to_json_file(data, output_dir, output_file_name):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, output_file_name)
    with open(output_path, "w", encoding="utf-8") as json_file:
        json_file.write(data)
    print(f"Extracted invoice JSON written to {output_path}")

main()