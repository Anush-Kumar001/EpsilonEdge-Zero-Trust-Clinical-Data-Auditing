# EpsilonEdge-Zero-Trust-Clinical-Data-Auditing

# 🛡️ EpsilonEdge: Zero-Trust Clinical Data Auditing

**Autonomous Semantic Auditing at the Edge using Local LLMs.**

---

## ⚠️ The Problem: Cloud AI violates Data Privacy
In the medical field, sending raw, unencrypted patient data (like blood pressure, diagnoses, and disease severity) to cloud-based LLMs (like ChatGPT or Claude) violates strict data privacy laws such as HIPAA and GDPR. Furthermore, synthetic medical datasets often suffer from **"Semantic Blindness"**—biological contradictions where data points make no clinical sense (e.g., a patient with "Severe Hypotension" having a blood pressure of `170/110`). 

## 💡 The Solution: EpsilonEdge
EpsilonEdge is a 100% offline, zero-trust multi-agent system. It leverages a locally hosted Llama 3.2 model to autonomously scan, flag, and correct clinical contradictions in medical datasets. 

Because the engine runs completely at the edge, **no patient data ever leaves the local machine**, ensuring absolute privacy compliance while maintaining pristine data integrity.

---

## ⚙️ Tech Stack
* **Frontend:** Streamlit (Python) for a responsive, real-time analytics dashboard.
* **Backend:** Python, Pandas for heavy data manipulation.
* **Edge AI Engine:** Ollama running Llama 3.2 locally on device.

---

## 📂 Project Architecture
```text
EpsilonEdge/
├── data/
│   ├── flawed_medical_data.csv   # The raw, contradictory dataset
│   └── clean_medical_data.csv    # The final, AI-validated dataset
├── src/
│   ├── doctor_agent.py           # Strict JSON prompt engineering & Llama 3.2 connection
│   └── auditor_agent.py          # The autonomous auditing loop and auto-correction logic
├── ui/
│   └── dashboard.py              # The Streamlit interactive interface
├── requirements.txt              # Project dependencies
└── README.md                     # You are here!





