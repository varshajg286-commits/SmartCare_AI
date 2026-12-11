import streamlit as st
import pandas as pd
import random
from datetime import datetime

st.set_page_config(
    page_title="SmartCare AI",
    page_icon="❤️",
    layout="wide"
)

st.title("❤️ SmartCare AI")
st.subheader("Real-Time Health Monitoring and Caregiver Assistance")
st.info("Software simulation for Alzheimer’s patient monitoring. No GPS or hardware is used.")

# Patient details
st.sidebar.header("Patient Details")
patient_name = st.sidebar.text_input("Patient Name", "Patient 01")
patient_id = st.sidebar.text_input("Patient ID", "SC001")

# Simulation scenario
st.sidebar.header("Simulation Settings")
scenario = st.sidebar.selectbox(
    "Choose a scenario",
    [
        "Normal Monitoring",
        "Low Oxygen Warning",
        "High Heart Rate Warning",
        "High Temperature Warning",
        "Fall Detection Simulation"
    ]
)

def generate_reading(scenario):
    heart_rate = random.randint(65, 100)
    spo2 = random.randint(95, 100)
    temperature = round(random.uniform(36.2, 37.2), 1)
    movement = "Normal"

    if scenario == "Low Oxygen Warning":
        spo2 = random.randint(85, 91)

    elif scenario == "High Heart Rate Warning":
        heart_rate = random.randint(125, 140)

    elif scenario == "High Temperature Warning":
        temperature = round(random.uniform(38.1, 39.0), 1)

    elif scenario == "Fall Detection Simulation":
        movement = "Possible Fall"

    alerts = []

    if spo2 < 92:
        alerts.append("Low oxygen reading")

    if heart_rate > 120:
        alerts.append("High heart rate reading")

    if temperature > 38:
        alerts.append("High temperature reading")

    if movement == "Possible Fall":
        alerts.append("Possible fall detected")

    return {
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Heart Rate": heart_rate,
        "SpO2": spo2,
        "Temperature": temperature,
        "Movement": movement,
        "Alert": ", ".join(alerts) if alerts else "Normal"
    }

if "history" not in st.session_state:
    st.session_state.history = []

st.write("### Patient Information")
st.write("Patient:", patient_name)
st.write("Patient ID:", patient_id)

if st.button("Generate Health Reading"):
    reading = generate_reading(scenario)
    st.session_state.history.append(reading)
    st.session_state.history = st.session_state.history[-20:]

if st.session_state.history:
    latest = st.session_state.history[-1]

    st.write("### Current Health Readings")

    col1, col2, col3 = st.columns(3)

    col1.metric("Heart Rate", str(latest["Heart Rate"]) + " BPM")
    col2.metric("SpO2", str(latest["SpO2"]) + "%")
    col3.metric("Temperature", str(latest["Temperature"]) + " °C")

    st.write("### Movement Status")
    st.write(latest["Movement"])

    st.write("### Caregiver Alert")

    if latest["Alert"] == "Normal":
        st.success("No simulated warning detected.")
    else:
        st.warning(latest["Alert"])

    df = pd.DataFrame(st.session_state.history)

    st.write("### Health Monitoring History")
    st.dataframe(df, use_container_width=True)

    st.write("### Heart Rate History")
    st.line_chart(df.set_index("Time")["Heart Rate"])

    st.write("### SpO2 History")
    st.line_chart(df.set_index("Time")["SpO2"])

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Health Report",
        csv,
        "health_report.csv",
        "text/csv"
    )
else:
    st.info("Click Generate Health Reading to start the simulation.")

st.caption("Educational prototype only. Simulated readings are not real medical measurements or a diagnostic tool.")