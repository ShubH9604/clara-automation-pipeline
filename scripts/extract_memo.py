import json, sys, re, os

file_path = sys.argv[1]
account_id = "ACC001"

with open(file_path) as f:
    text = f.read()

memo = {
    "account_id": account_id,
    "company_name": None,
    "business_hours": {},
    "office_address": None,
    "services_supported": [],
    "emergency_definition": [],
    "questions_or_unknowns": []
}

name = re.search(r'company name is (.*)', text, re.I)
if name: memo["company_name"] = name.group(1)

if "24/7" in text:
    memo["business_hours"] = {"days":"all","start":"00:00","end":"23:59","timezone":"IST"}

services = re.search(r'provide (.*)', text, re.I)
if services:
    memo["services_supported"] = [s.strip() for s in services.group(1).split(",")]

emergency = re.search(r'emergency includes (.*)', text, re.I)
if emergency:
    memo["emergency_definition"] = [e.strip() for e in emergency.group(1).split(",")]

addr = re.search(r'located at (.*)', text, re.I)
if addr: memo["office_address"] = addr.group(1)

outdir = f"outputs/accounts/{account_id}/v1"
os.makedirs(outdir, exist_ok=True)

with open(f"{outdir}/memo.json","w") as f:
    json.dump(memo,f,indent=2)

print("Memo generated successfully")