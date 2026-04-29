import json
import hmac
import hashlib
import os
import requests
from datetime import datetime, timezone

URL = "https://b12.io/apply/submission"
SECRET = os.environ["B12_SIGNING_SECRET"]

payload = {
    "timestamp": datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"),
    "name": "Iqra Khalid",
    "email": "iqrakhal02@gmail.com",
    "resume_link": "https://drive.google.com/file/d/1pNyz93y0qD_uREG5Mg_NNFa8HzGW7IQK/view?usp=sharing",
    "repository_link": os.environ["GITHUB_REPOSITORY_URL"],
    "action_run_link": os.environ["GITHUB_ACTION_RUN_URL"],
}

body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")

signature = hmac.new(
    SECRET.encode("utf-8"),
    body,
    hashlib.sha256
).hexdigest()

headers = {
    "Content-Type": "application/json",
    "X-Signature-256": f"sha256={signature}",
}

response = requests.post(URL, data=body, headers=headers)
print("Status:", response.status_code)
print("Response:", response.text)

response.raise_for_status()

receipt = response.json()["receipt"]
print("Receipt:", receipt)