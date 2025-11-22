import requests
import json

url = "http://localhost:8000/run"
payload = {"topic": "Agentic AI"}
headers = {"Content-Type": "application/json"}

try:
    print(f"Sending request to {url} with payload: {payload}")
    response = requests.post(url, json=payload, headers=headers)
    response.raise_for_status()
    print("Response status code:", response.status_code)
    print("Response body:")
    print(json.dumps(response.json(), indent=2))
except requests.exceptions.RequestException as e:
    print(f"Error sending request: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Server response: {e.response.text}")
