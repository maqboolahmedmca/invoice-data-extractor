import os
from dotenv import load_dotenv
import requests

# ============= CONFIG =============
load_dotenv()
base_url = os.environ.get("BASE_LOCAL_LLM_URL")
local_llm_auth_url = base_url + os.environ.get("LOCAL_LLM_AUTH_URL")
local_llm_api_url = base_url + os.environ.get("LOCAL_LLM_API_URL")
local_llm_auth_url_email = os.environ.get("LOCAL_WEBUI_EMAIL")
local_llm_auth_url_password = os.environ.get("LOCAL_WEBUI_PASSWORD")
# =================================

def get_local_llm_token():
    auth_response = requests.post(local_llm_auth_url, json={"email": local_llm_auth_url_email, "password": local_llm_auth_url_password})
    TOKEN = auth_response.json().get("token", "")
    print("Auth Token created")
    return TOKEN

def generate_invoice_json_from_local_llm(model, prompt_text, token):
    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt_text
            }
        ]
    }
    response = requests.post(local_llm_api_url, 
                             json=payload, 
                             headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
    
    try:
        response_content = response.json().get('choices', [])[0].get('message', {}).get('content', '')
        print("Parsed JSON object")
        return response_content
    except:
        print("Failed to parse JSON:")
        print("Raw content:", response)
    