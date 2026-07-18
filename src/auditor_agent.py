import pandas as pd
import os
import time
from doctor_agent import analyze_patient_record

def run_autonomous_audit(input_file, output_file):
    print(f"🔄 Starting Autonomous Audit on: {input_file}\n")
    
    if not os.path.exists(input_file):
        print("❌ Error: Input CSV not found!")
        return

    # Load the dataset AND only take the first 50 rows for fast testing
    df = pd.read_csv(input_file, encoding='utf-8-sig').head(50)
    df.columns = df.columns.str.strip()
    
    corrected_rows = 0

    # Scan every patient row
    for index, row in df.iterrows():
        print(f"🔍 Auditing Patient #{row['id']} ({row['disease']} | BP: {row['blood_pressure']})...")
        
        # Send data to your local AI Doctor Agent
        diagnosis = analyze_patient_record(
            age=row['age'], 
            disease=row['disease'], 
            severity=row['severity'], 
            bp_string=row['blood_pressure']
        )
        
        # Check if the AI flagged a biological contradiction
        if diagnosis and not diagnosis.get("is_biologically_possible", True):
            print(f"   🚨 ANOMALY DETECTED: {diagnosis.get('reasoning')}")
            
            # The Autonomous Rewrite: Apply the AI's suggested fix to the dataframe
            new_bp = diagnosis.get("suggested_fix")
            print(f"   🔧 AUTONOMOUS REWRITE: Changing BP from {row['blood_pressure']} -> {new_bp}\n")
            
            df.at[index, 'blood_pressure'] = new_bp
            corrected_rows += 1
        else:
            print("   ✅ Validated: Semantically Sound.\n")
            
        time.sleep(1) # Small pause so you can watch the terminal work
        
    # Save the completely validated and corrected dataset
    df.to_csv(output_file, index=False)
    print(f"🎯 Audit Complete! {corrected_rows} anomalies fixed.")
    print(f"💾 Clean dataset saved securely to: {output_file}")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_csv = os.path.join(base_dir, "data", "flawed_medical_data.csv")
    output_csv = os.path.join(base_dir, "data", "clean_medical_data.csv")
    
    run_autonomous_audit(input_csv, output_csv)