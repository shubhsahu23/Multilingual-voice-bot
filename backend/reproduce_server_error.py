import requests
import json

url = "http://localhost:8000/chat"
payload = {
    "message": "subscription",
    "driver_id": "DRV003"
}
headers = {'Content-Type': 'application/json'}

try:
    print(f"Sending POST to {url}")
    response = requests.post(url, json=payload, headers=headers)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Request failed: {e}")
