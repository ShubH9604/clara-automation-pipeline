# Clara Answers — Zero-Cost Automation Pipeline

## 📌 Overview
This project implements a zero-cost automation system that converts demo call transcripts into Retell AI agent configurations and automatically updates them after onboarding calls.

The system demonstrates:

- Systems thinking
- Automation pipeline design
- Version-controlled agent updates
- Prompt engineering
- Zero-cost infrastructure
- Reproducibility

---

## 🧠 Architecture

```
Demo Transcript → Memo Extraction → Agent Spec v1
Onboarding Transcript → Memo Update → Agent Spec v2
v1 vs v2 → Diff Engine → Changelog
```

---

## 🛠 Tech Stack

| Purpose | Tool |
|---------|------|
| Automation | n8n (local Docker) |
| Processing | Python |
| Storage | Local JSON |
| Version Diff | DeepDiff |
| Containerization | Docker |

---

## ⚙️ How to Run Locally

### 1️⃣ Clone Repository
```bash
git clone <your_repo_url>
cd clara-automation
```

### 2️⃣ Setup Python Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3️⃣ Run Demo Pipeline (Generate Agent v1)
```bash
python scripts/extract_memo.py data/demo_calls/demo_001.txt
python scripts/generate_agent.py
```

### 4️⃣ Run Onboarding Update Pipeline (Generate Agent v2)
```bash
python scripts/update_memo.py
python scripts/generate_agent_v2.py
python scripts/diff_versions.py
```

---

## 📂 Output Structure

```
outputs/accounts/<account_id>/
   v1/  → Initial agent configuration
   v2/  → Updated agent configuration
   changes.json → Version difference log
```

---

## 🤖 Retell Setup (Manual Import)

If API access is unavailable on free tier:

1. Login to Retell dashboard
2. Create new agent
3. Copy system prompt from `agent_spec.json`
4. Configure business hours & routing rules
5. Save agent

---

## 🔁 n8n Workflow Setup

Workflow export available in:

```
/workflows/n8n_workflow_export.json
```

### To Run n8n:

1. Start Docker Desktop
2. Run:
```bash
docker compose up -d
```
3. Open browser:
```
http://localhost:5678
```
4. Import workflow JSON

---

## ⚠️ Known Limitations

- Rule-based extraction may miss unusual phrasing
- No direct Retell API integration (free-tier limitation)
- No speech-to-text (transcripts assumed as input)

---

## 🚀 Production Improvements (Future Scope)

- LLM-based intelligent extraction
- Direct Retell API integration
- Web dashboard for monitoring
- Cloud database storage
- Multi-account batch processing

---

## 🧪 Example Execution

### Demo Processing
```bash
python scripts/extract_memo.py data/demo_calls/demo_001.txt
python scripts/generate_agent.py
```

### Onboarding Update
```bash
python scripts/update_memo.py
python scripts/generate_agent_v2.py
python scripts/diff_versions.py
```

---

## 🏆 Submission Contents

- `/workflows` → n8n workflow exports
- `/outputs/accounts` → Versioned agent outputs
- `/scripts` → Processing scripts
- `/README.md` → Documentation
- `/requirements.txt` → Dependencies list

---

## 👨‍💻 Author

**Shubh Kalaria**  
Automation & AI Systems Enthusiast

---

## 🎯 Final Result

This project delivers a complete zero-cost automation pipeline that:

✔ Converts demo calls into AI agent configs  
✔ Updates agents after onboarding  
✔ Tracks version changes  
✔ Maintains structured outputs  
✔ Runs fully locally  
✔ Requires no paid APIs  

Designed to simulate real-world automation systems used in AI operations.