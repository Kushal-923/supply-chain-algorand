import pandas as pd
from sklearn.ensemble import IsolationForest
import json

def detect_anomalies(csv_file="shipping_telemetry.csv"):
    print("🧠 AI Agent initializing... reading telemetry data.")
    df = pd.read_csv(csv_file)
    
    # We only want the AI to look at the physical sensor metrics
    features = df[['temperature_celsius', 'vibration_g']]
    
    # Initialize the Machine Learning model
    # We set contamination=0.05 because we injected a 5% failure rate earlier
    model = IsolationForest(contamination=0.05, random_state=42)
    
    print("🔍 Scanning for supply chain risks...")
    # The AI scores every row. It returns 1 for Normal, and -1 for Anomaly.
    df['anomaly_score'] = model.fit_predict(features)
    
    # Filter out everything except the anomalies
    risks = df[df['anomaly_score'] == -1].copy()
    
    print(f"🚨 ALERT: Detected {len(risks)} critical shipping anomalies!")
    
    # Format the data for our Algorand Smart Contract
    alerts_to_log = []
    for index, row in risks.iterrows():
        # Figure out the context of the failure
        if row['temperature_celsius'] > 10.0:
            risk_type = "Cold Chain Failure"
        else:
            risk_type = "High Impact / Drop"
            
        alert = {
            "shipment_id": row['shipment_id'],
            "risk_type": risk_type,
            "details": f"Temp: {row['temperature_celsius']}C, Vib: {row['vibration_g']}g"
        }
        alerts_to_log.append(alert)
        
    return alerts_to_log

if __name__ == "__main__":
    alerts = detect_anomalies()
    
    # Print the first 3 alerts to verify the formatting
    print("\n📦 Sample Alerts Ready for Blockchain Insertion:")
    print(json.dumps(alerts[:3], indent=2))