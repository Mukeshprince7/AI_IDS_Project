import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(
    page_title="AI Intrusion Detection System",
    layout="wide"
)

st.title("🛡 AI-Driven Intrusion Detection System")

st.subheader("Real-Time Threat Monitoring Dashboard")

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Packets", random.randint(1000, 5000))
col2.metric("Suspicious Packets", random.randint(10, 100))
col3.metric("Threat Level", "HIGH")

# Live Alert Section
st.subheader("🚨 Live Threat Alerts")

alerts = pd.DataFrame({
    "Source IP": [
        "192.168.1.5",
        "10.0.0.12",
        "172.16.0.9"
    ],
    "Threat Type": [
        "DDoS",
        "Port Scan",
        "Suspicious Traffic"
    ],
    "Severity": [
        "High",
        "Medium",
        "High"
    ]
})

st.table(alerts)

# Packet Analytics
st.subheader("📊 Packet Analytics")

chart_data = pd.DataFrame({
    "Packets": [100, 200, 150, 300, 250]
})

st.line_chart(chart_data)

# Threat Logs
st.subheader("📝 Threat Logs")

st.code("""
[ALERT] Suspicious Packet Detected
[ALERT] Malicious Traffic Found
[ALERT] AI Threat Prediction Triggered
""")

st.success("AI IDS System Running Successfully")