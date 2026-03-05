import json, os

account_id = "ACC001"
memo_path = f"outputs/accounts/{account_id}/v1/memo.json"

with open(memo_path) as f:
    memo = json.load(f)

agent = {
    "agent_name": memo["company_name"] + " Agent",
    "voice_style": "professional",
    "business_hours": memo["business_hours"],
    "services": memo["services_supported"],
    "emergency": memo["emergency_definition"],
    "version": "v1"
}

with open(f"outputs/accounts/{account_id}/v1/agent_spec.json","w") as f:
    json.dump(agent,f,indent=2)

print("Agent spec generated")