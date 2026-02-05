import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(layout="wide")

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "telemetry.csv"

df = pd.read_csv(DATA_PATH)

st.title("Satellite Telemetry Anomaly Detection")

st.subheader("Temperature Monitoring")
st.line_chart(df["temperature"])

st.subheader("Detected Anomalies")
st.dataframe(df[df["anomaly"] == 1])



