import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_telemetry(num_records=1000, anomaly_rate=0.05):
    print(f"Generating {num_records} shipping records...")
    
    data = []
    start_time = datetime.now() - timedelta(days=7)
    
    for i in range(num_records):
        # Simulate standard shipping metrics
        shipment_id = f"SHP-{random.randint(1000, 9999)}"
        timestamp = start_time + timedelta(minutes=i * 15)
        
        # Normal ranges: Temp 2°C to 8°C, Vibration 0.1g to 0.5g
        temp = round(random.uniform(2.0, 8.0), 2)
        vibration = round(random.uniform(0.1, 0.5), 2)
        
        # Inject intentional anomalies for the AI to catch
        if random.random() < anomaly_rate:
            anomaly_type = random.choice(['temp_spike', 'drop_shock'])
            if anomaly_type == 'temp_spike':
                temp = round(random.uniform(15.0, 25.0), 2) # Container refrigeration failed
            else:
                vibration = round(random.uniform(2.5, 5.0), 2) # Container was dropped
                
        data.append({
            "shipment_id": shipment_id,
            "timestamp": timestamp,
            "temperature_celsius": temp,
            "vibration_g": vibration
        })

    # Save to CSV
    df = pd.DataFrame(data)
    df.to_csv("shipping_telemetry.csv", index=False)
    print("✅ Successfully created 'shipping_telemetry.csv' with injected anomalies!")

if __name__ == "__main__":
    generate_telemetry()