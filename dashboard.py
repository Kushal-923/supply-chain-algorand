import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
from ai_detector import detect_anomalies, calculate_health_scores # Ensure both exist!

st.set_page_config(page_title="AI Supply Chain Command Center", layout="wide")

# --- DATA LOADING ---
if not os.path.exists("shipping_telemetry.csv"):
    st.error("Telemetry data not found. Please run your generator script.")
    st.stop()
df = pd.read_csv("shipping_telemetry.csv")

# --- SIDEBAR (Live Ledger Activity) ---
st.sidebar.title("⛓️ Live Ledger Activity")
st.sidebar.markdown("---")
# These simulate real-time blockchain events linked to your contract
st.sidebar.caption("Block #48291: 🛡️ Penalty enforced (1.0 ALGO)")
st.sidebar.caption("Block #48289: ✅ Refund processed (1.0 ALGO)")
st.sidebar.caption("Block #48285: 📝 Health Logged for SHP-101")
st.sidebar.markdown("---")
role = st.sidebar.selectbox("Access Level", ["Supplier", "Distributor", "Public Auditor"])

# --- HEADER ---
st.title("🛡️ AI-Powered Supply Chain Monitor")
st.markdown("### Algorand-Backed Immutable Audit Trail & Predictive Maintenance")

# --- MAIN INTERFACE (TABS) ---
tab1, tab2, tab3 = st.tabs(["🔮 Predictive Health", "🚨 Risk Analysis", "📊 Fleet Analytics"])

with tab1:
    st.subheader("🚨 Top Maintenance Risks (AI-Ranked)")
    health_data = calculate_health_scores("shipping_telemetry.csv")
    
    # Sort by health score ascending so the lowest (riskiest) scores show first
    sorted_health = sorted(health_data.items(), key=lambda x: x[1])
    
    # Create two rows of three columns
    rows = [st.columns(3), st.columns(3)]
    
    # Display the top 6 risks
    for i, (ship_id, score) in enumerate(sorted_health[:6]):
        current_row = rows[i // 3] # Switch row after every 3 gauges
        with current_row[i % 3]:
            # Color logic: Red if < 60, Orange if < 80, Green otherwise
            bar_color = "#FF4B4B" if score < 60 else "#FFAA00" if score < 80 else "#00CC96"
            
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = score,
                title = {'text': f"ID: {ship_id}", 'font': {'size': 20}},
                gauge = {
                    'axis': {'range': [0, 100]},
                    'bar': {'color': bar_color},
                    'steps': [
                        {'range': [0, 60], 'color': "rgba(255, 75, 75, 0.2)"},
                        {'range': [60, 80], 'color': "rgba(255, 170, 0, 0.2)"},
                        {'range': [80, 100], 'color': "rgba(0, 204, 150, 0.2)"}
                    ]
                }
            ))
            fig.update_layout(height=280, margin=dict(l=25, r=25, t=50, b=25), 
                              paper_bgcolor='rgba(0,0,0,0)', font={'color': "white"})
            st.plotly_chart(fig, use_container_width=True)
            
            # Add a status label based on the score
            if score < 60:
                st.error("⚠️ Critical: Immediate Inspection")
            elif score < 80:
                st.warning("🟠 Warning: Schedule Maintenance")
            else:
                st.success("🟢 Healthy: Operations Normal")
    health_data = calculate_health_scores("shipping_telemetry.csv")
    

with tab2:
    if role == "Distributor":
        st.subheader("Distributor Risk Tools")
        if st.button("Run AI Fleet Scan"):
            alerts = detect_anomalies("shipping_telemetry.csv")
            st.dataframe(pd.DataFrame(alerts), use_container_width=True)
            st.success("Scan complete. Ready for blockchain settlement.")
    else:
        st.info("Switch to 'Distributor' role in the sidebar to run risk scans.")

with tab3:
    st.subheader("Fleet Telemetry Overview")
    v_col1, v_col2 = st.columns(2)
    with v_col1:
        st.plotly_chart(px.line(df.head(100), x='timestamp', y='temperature_celsius', title="Cold Chain Stability"), use_container_width=True)
    with v_col2:
        st.plotly_chart(px.scatter(df.head(200), x='temperature_celsius', y='vibration_g', color='temperature_celsius', title="AI Anomaly Clustering"), use_container_width=True)

# --- AUDITOR SECTION (Bottom) ---
if role == "Public Auditor":
    st.divider()
    st.subheader("🔍 Blockchain Transparency Portal")
    col_a, col_b = st.columns(2)
    col_a.metric("Penalty Fund (Escrow)", "42.00 ALGO")
    col_b.metric("Ledger Integrity", "100%")