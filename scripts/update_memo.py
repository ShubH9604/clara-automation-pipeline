import json, re, os

account_id = "ACC001"

with open(f"outputs/accounts/{account_id}/v1/memo.json") as f:
    memo = json.load(f)

with open("data/onboarding_calls/onboard_001.txt") as f:
    text = f.read()

services = re.search(r'add (.*) service', text, re.I)
if services:
    memo["services_supported"].append(services.group(1).strip())

if "monday to saturday" in text.lower():
    memo["business_hours"] = {
        "days": "Mon-Sat",
        "start": "09:00",
        "end": "18:00",
        "timezone": "IST"
    }

emergency = re.search(r'emergency also includes (.*)', text, re.I)
if emergency:
    memo["emergency_definition"].append(emergency.group(1).strip())

outdir = f"outputs/accounts/{account_id}/v2"
os.makedirs(outdir, exist_ok=True)

with open(f"{outdir}/memo.json","w") as f:
    json.dump(memo,f,indent=2)

print("Memo updated to v2")