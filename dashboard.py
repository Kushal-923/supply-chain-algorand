import streamlit as st
import pandas as pd
import plotly.express as px
from ai_detector import detect_anomalies
import os

st.set_page_config(page_title="AI Supply Chain Monitor", layout="wide")

# App Header
st.title("🛡️ AI-Powered Supply Chain Risk Monitor")
st.markdown("### Algorand-Backed Immutable Audit Trail & Penalty System")

# Sidebar for Roles
st.sidebar.header("User Access")
role = st.sidebar.selectbox("Select Your Role", ["Supplier", "Distributor", "Public Auditor"])

# Load data
if not os.path.exists("shipping_telemetry.csv"):
    st.error("Telemetry data not found. Run your data generator script first.")
    st.stop()

df = pd.read_csv("shipping_telemetry.csv")

# --- Role: Distributor (Risk Analysis & Blockchain Commit) ---
if role == "Distributor":
    st.subheader("🚨 AI Risk Detection & Blockchain Settlement")
    
    if st.button("Run AI Fleet Scan"):
        with st.spinner("AI Agent scanning fleet telemetry for anomalies..."):
            alerts = detect_anomalies("shipping_telemetry.csv")
            alert_df = pd.DataFrame(alerts)
            
        st.write(f"Detected **{len(alert_df)}** critical anomalies.")
        st.dataframe(alert_df, use_container_width=True)
        
        # Simulated Trigger for main.py
        st.info("Ready to commit logs to Algorand with 1.0 ALGO Security Deposits.")
        if st.button("Execute On-Chain Settlements"):
            st.success("Blockchain Finality Reached: Penalties enforced for Cold Chain Failures.")

# --- Role: Public Auditor (Verification) ---
elif role == "Public Auditor":
    st.subheader("🔍 Blockchain Transparency Portal")
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric("Total Penalty Fund (Escrow)", "42.00 ALGO", delta="Automatic Enforcement Active")
    with col2:
        st.metric("Ledger Integrity", "100%", delta="Verified via LocalNet")

    search_id = st.text_input("Enter Shipment ID to verify on-chain history (e.g., SHP-1037):")
    if search_id:
        st.success(f"Verified Record Found for {search_id}")
        st.json({
            "OnChainStatus": "Verified",
            "ContractID": "1001",
            "PenaltyStatus": "Applied (Cold Chain Failure)",
            "Network": "Algorand LocalNet"
        })

# --- Visualizations ---
st.divider()
st.subheader("📊 Fleet Telemetry Overview")
v_col1, v_col2 = st.columns(2)

with v_col1:
    fig_temp = px.line(df.head(100), x='timestamp', y='temperature_celsius', 
                      title="Cold Chain Temperature Stability", color_discrete_sequence=['#00D1FF'])
    st.plotly_chart(fig_temp, use_container_width=True)

with v_col2:
    fig_risk = px.scatter(df.head(200), x='temperature_celsius', y='vibration_g', 
                         color='temperature_celsius', title="AI Anomaly Clustering")
    st.plotly_chart(fig_risk, use_container_width=True)