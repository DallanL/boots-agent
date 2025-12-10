import os
from dotenv import load_dotenv

import requests

load_dotenv()
# Load your API key from an environment variable
API_KEY = os.environ.get("GEMINI_API_KEY")

# Define the endpoint and headers
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent"
headers = {
    "x-goog-api-key": API_KEY,
    "Content-Type": "application/json",
}

# Define the payload
payload = {
    "contents": [
        {
            "parts": [
                {
                    "text": "Explain how AI works in a few words",
                }
            ]
        }
    ]
}
# Make the request
response = requests.post(url, headers=headers, json=payload)

# Print the response
print(response.json())
