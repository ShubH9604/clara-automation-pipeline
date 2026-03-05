from deepdiff import DeepDiff
import json, os

account_id = "ACC001"

with open(f"outputs/accounts/{account_id}/v1/memo.json") as f:
    v1 = json.load(f)

with open(f"outputs/accounts/{account_id}/v2/memo.json") as f:
    v2 = json.load(f)

diff = DeepDiff(v1, v2, ignore_order=True).to_dict()

with open(f"outputs/accounts/{account_id}/changes.json","w") as f:
    json.dump(diff,f,indent=2)

print("Changelog generated")