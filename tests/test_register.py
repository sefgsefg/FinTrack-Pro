import requests
import json

url = "http://127.0.0.1:8000/auth/register"
payload = {
    "email": "user@example.com",
    "password": "string",
    "role": "standard"
}
headers = {
    "accept": "application/json",
    "Content-Type": "application/json"
}

response = requests.post(url, json=payload, headers=headers)
print(f"Status Code: {response.status_code}")
print(f"Response Body: {json.dumps(response.json(), indent=2)}")
