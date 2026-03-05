import json, os

account_id = "ACC001"

with open(f"outputs/accounts/{account_id}/v2/memo.json") as f:
    memo = json.load(f)

agent = {
    "agent_name": memo["company_name"] + " Agent",
    "voice_style": "professional",
    "business_hours": memo["business_hours"],
    "services": memo["services_supported"],
    "emergency": memo["emergency_definition"],
    "version": "v2"
}

with open(f"outputs/accounts/{account_id}/v2/agent_spec.json","w") as f:
    json.dump(agent,f,indent=2)

print("Agent v2 generated")