import requests
import json

def analyze_patient_record(age, disease, severity, bp_string):
    """
    Sends patient data to the local Ollama model to check for clinical contradictions.
    """
    url = "http://localhost:11434/api/generate"
    
    # The prompt explicitly teaches the AI how to spot "Semantic Blindness"
    prompt = prompt = f"""You are a strict Medical AI Data Auditor.
    Analyze this synthetic patient record for clinical contradictions:
    - Age: {age}
    - Disease: {disease}
    - Severity: {severity}
    - Blood Pressure: {bp_string}

    RULES:
    1. ONLY flag a contradiction if the Disease directly affects Blood Pressure (e.g., Hypertension or Hypotension). 
    2. Do NOT flag unrelated diseases like GERD, Asthma, Migraines, or Diabetes unless their BP is physically impossible for a human.
    3. If there is a contradiction, your suggested fix MUST ONLY be the numeric string (e.g., "160/95" or "90/60"). Do not add any words.

    Respond ONLY in valid JSON format exactly like this:
    {{
        "is_biologically_possible": true or false,
        "reasoning": "Explain why.",
        "suggested_fix": "Numeric string only (e.g. '140/90'). If true, output 'None'."
    }}
    """

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "format": "json" # This crucial flag forces Ollama to only output JSON data
    }

    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            raw_result = response.json()['response']
            # Parse the text into a real Python dictionary
            structured_data = json.loads(raw_result)
            return structured_data
        else:
            return {"error": f"API Error {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}

# --- Quick Test ---
if __name__ == "__main__":
    print("🩺 Booting Doctor Agent to check a flawed record...")
    
    # We pass it a deliberate contradiction: Severe Hypertension with a perfect 117/76 BP
    test_result = analyze_patient_record(
        age=32, 
        disease="Hypertension", 
        severity="Severe", 
        bp_string="117/76"
    )
    
    print("\n🚨 Agent Diagnosis:")
    print(json.dumps(test_result, indent=4))