# Telangana PDS Analytics
## Multi-Dimensional Shop Performance Clustering and Anomaly Profiling

### Overview
This project analyzes 7.5 years of Telangana Public Distribution System (PDS) data to segment Fair Price Shops (FPS) into behavioral clusters and detect anomalous shops using unsupervised machine learning.

### Domain
Public Distribution System & Supply Chain Logistics

### Dataset
- **Source:** Telangana Open Data Portal
- **Transactions Data:** Monthly commodity distribution per shop (2023–2025)
- **Card Status Data:** Ration card entitlements per shop (2023–2025)
- **FPS Locations:** Shop coordinates and status

### Project Structure
```
pds_analytics/
├── data/raw/
│   ├── transactions/
│   ├── card_status/
│   └── fps_locations/
├── notebooks/
│   └── eda_and_modeling.ipynb
├── app.py
├── requirements.txt
└── README.md
```

### Approach
1. Data Integration — Triple join on shopNo and distCode
2. EDA — Trend analysis, correlation, seasonality, outlier detection
3. Feature Engineering — Utilization ratio, portability rate, volatility
4. Clustering — PCA, K-Means (K=5), DBSCAN anomaly detection
5. Dashboard — Interactive Streamlit app with geospatial map

### Results
- 5 behavioral clusters identified
- 415 anomalous shops flagged by DBSCAN
- Urban districts (Hyderabad, Medchal, Ranga Reddy) show highest anomaly concentration

### Tech Stack
Python, Pandas, Scikit-Learn, Streamlit, Folium, Matplotlib, Seaborn

### How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
```