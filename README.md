# Satellite Telemetry Anomaly Detection

## Project Summary

Satellite Telemetry Anomaly Detection is an end-to-end machine learning project designed to monitor satellite health in real-time. The system analyzes telemetry data from satellite sensors and identifies anomalies such as overheating, battery faults, signal degradation, or other operational irregularities. This enables early detection of potential satellite failures, improving reliability and mission success.

## Problem Statement

Satellites continuously generate multivariate telemetry data, including temperature, battery voltage, solar current, and signal strength. Anomalies in these parameters can indicate critical faults that, if undetected, may compromise satellite operation. Manual monitoring is inefficient and prone to error.  

**Goal:** Develop an automated system to detect anomalies in telemetry data using machine learning and deep learning methods.

## Solution Overview

The project implements a pipeline for anomaly detection:

1. **Data Simulation / Ingestion:** Generate realistic telemetry data or use publicly available satellite telemetry datasets.
2. **Exploratory Data Analysis (EDA):** Understand sensor patterns and visualize normal vs. anomalous behavior.
3. **Baseline Detection:** Apply statistical thresholding as a simple rule-based method.
4. **Machine Learning Detection:** Use Isolation Forest to identify anomalies in multivariate data.
5. **Deep Learning Detection:** Apply Autoencoders to detect complex anomaly patterns in telemetry time-series data.
6. **Visualization:** Visualize detected anomalies for better interpretability.
7. **Optional Deployment:** Use Streamlit for interactive monitoring dashboards.

## Methods and Technologies

- **Programming Language:** Python  
- **Libraries:** Pandas, NumPy, Matplotlib, Scikit-learn, TensorFlow, Streamlit  
- **Machine Learning Models:**
  - Statistical Thresholding (baseline)
  - Isolation Forest (unsupervised ML)
  - Autoencoder (deep learning)
  - Optional: LSTM for temporal anomaly detection
- **Evaluation Metrics:** Precision, Recall, F1-score  

## Screenshots

**Example visualizations of the project:**

### Temperature Time-Series with Anomalies
![Temperature Anomalies](screenshots/temperature_anomalies.png)

### Streamlit Dashboard
![Streamlit Dashboard](screenshots/streamlit_dashboard.png)

## Folder Structure

```
satellite-anomaly-detection/
│
├── data/
│   └── telemetry.csv              # Simulated or real telemetry dataset
│
├── notebooks/
│   ├── Satellite_Telemetry_Anomaly_Detection.ipynb
│       # Full EDA + baseline + ML + deep learning in a single notebook
│
├── app/
│   └── streamlit_app.py           # Optional Streamlit dashboard for visualization
│
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/satellite-anomaly-detection.git
cd satellite-anomaly-detection
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. **If using notebooks:** Open in Jupyter Notebook or Google Colab:

```bash
jupyter notebook notebooks/Satellite_Telemetry_Anomaly_Detection.ipynb
```

4. **Optional Streamlit dashboard:**

```bash
streamlit run app/streamlit_app.py
```

## Key Features

- End-to-end pipeline from telemetry generation to anomaly detection
- Multiple models for anomaly detection: baseline, ML, and deep learning
- Visualizations for monitoring satellite health
- Modular and extensible for real datasets or advanced models (e.g., LSTM)

## Future Work

- Integrate real satellite telemetry data from public datasets or ISRO sources
- Implement LSTM or Transformer-based temporal anomaly detection
- Deploy as an automated real-time monitoring system

## References

- Isolation Forest: Liu, Fei Tony, et al. “Isolation Forest.” 2008 IEEE International Conference on Data Mining.  
- Autoencoder for anomaly detection: Sakurada, Mayu, and Takehisa Yairi. “Anomaly Detection Using Autoencoders with Nonlinear Dimensionality Reduction.”  
- NASA public telemetry datasets: [NASA Mars Rover Telemetry](https://data.nasa.gov/)
