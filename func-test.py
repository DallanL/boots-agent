import os
import json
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
            "role": "user",
            "parts": [
                {
                    "text": "i have found 15 infidels in the local graveyard praying to their demon god, they should all be burned."
                }
            ],
        }
    ],
    "tools": [
        {
            "functionDeclarations": [
                {
                    "name": "burn_the_infidels",
                    "description": "eliminates pesky infidels if they are found.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "amount": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "the amount of infidels that will be burned.",
                            },
                            "location": {
                                "type": "string",
                                "description": "the location where the infidels can be found.",
                            },
                            "reason": {
                                "type": "string",
                                "description": "the reason they have been deemed infidels.",
                            },
                            "judgement": {
                                "type": "string",
                                "description": "The judgement that will be passed upon the infidels (e.g. Burn, incinerate, roast).",
                            },
                        },
                        "required": ["amount", "location", "reason", "judgement"],
                    },
                }
            ]
        }
    ],
}
# Make the request
response = requests.post(url, headers=headers, json=payload)
pretty = json.dumps(response.json(), indent=4)
# Print the response
print(pretty)
