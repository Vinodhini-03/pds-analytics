import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="Telangana PDS Analytics",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Professional Government-Style CSS ──────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@300;400;600;700&family=Source+Serif+4:wght@400;600&display=swap');

/* Reset & Base */
html, body, [class*="css"] {
    font-family: 'Source Sans 3', sans-serif;
}

/* Hide Streamlit branding */
#MainMenu, footer, header { visibility: hidden; }

/* Page background */
.stApp {
    background-color: #F4F6F8;
}

/* Top government header bar */
.gov-header {
    background: linear-gradient(135deg, #1a3a5c 0%, #0d2137 100%);
    padding: 18px 32px;
    border-bottom: 4px solid #E8901A;
    margin: -1rem -1rem 1.5rem -1rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.gov-header-title {
    color: #FFFFFF;
    font-family: 'Source Serif 4', serif;
    font-size: 1.5rem;
    font-weight: 600;
    letter-spacing: 0.3px;
    margin: 0;
}
.gov-header-sub {
    color: #A8C4E0;
    font-size: 0.78rem;
    margin: 3px 0 0 0;
    letter-spacing: 0.8px;
    text-transform: uppercase;
}
.gov-badge {
    background: #E8901A;
    color: white;
    padding: 4px 12px;
    border-radius: 3px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* Section headers */
.section-header {
    font-family: 'Source Serif 4', serif;
    font-size: 1.05rem;
    font-weight: 600;
    color: #1a3a5c;
    border-left: 4px solid #E8901A;
    padding-left: 10px;
    margin: 1.5rem 0 1rem 0;
}

/* KPI Cards */
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #DDE3EA;
    border-top: 3px solid #1a3a5c;
    border-radius: 4px;
    padding: 16px 20px;
    text-align: center;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.kpi-value {
    font-size: 1.9rem;
    font-weight: 700;
    color: #1a3a5c;
    line-height: 1;
    margin: 4px 0;
}
.kpi-label {
    font-size: 0.72rem;
    color: #6B7A8D;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    font-weight: 600;
}
.kpi-delta {
    font-size: 0.78rem;
    color: #27AE60;
    margin-top: 4px;
}
.kpi-delta-warn {
    font-size: 0.78rem;
    color: #E74C3C;
    margin-top: 4px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #1a3a5c !important;
}
[data-testid="stSidebar"] * {
    color: #D0DDE9 !important;
}
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stMultiSelect label {
    color: #A8C4E0 !important;
    font-size: 0.75rem !important;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] .sidebar-logo {
    text-align: center;
    padding: 1rem 0 1.5rem 0;
    border-bottom: 1px solid #2d5278;
    margin-bottom: 1.5rem;
}
[data-testid="stSidebar"] .sidebar-logo p {
    color: #FFFFFF !important;
    font-family: 'Source Serif 4', serif !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    margin: 0 !important;
}
[data-testid="stSidebar"] .sidebar-logo small {
    color: #A8C4E0 !important;
    font-size: 0.7rem !important;
    letter-spacing: 1px;
    text-transform: uppercase;
}

/* Info box */
.info-box {
    background: #EBF3FB;
    border: 1px solid #AED3EF;
    border-left: 4px solid #1a3a5c;
    border-radius: 3px;
    padding: 10px 14px;
    font-size: 0.82rem;
    color: #1a3a5c;
    margin: 0.5rem 0;
}

/* Warning box */
.warn-box {
    background: #FEF3E2;
    border: 1px solid #F5C88A;
    border-left: 4px solid #E8901A;
    border-radius: 3px;
    padding: 10px 14px;
    font-size: 0.82rem;
    color: #7A4A00;
    margin: 0.5rem 0;
}

/* Shop profile card */
.shop-profile {
    background: #FFFFFF;
    border: 1px solid #DDE3EA;
    border-radius: 4px;
    padding: 20px 24px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}
.shop-profile h4 {
    font-family: 'Source Serif 4', serif;
    color: #1a3a5c;
    margin: 0 0 4px 0;
    font-size: 1rem;
}
.shop-profile .cluster-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 2px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

/* Metric row */
.metric-row {
    display: flex;
    gap: 12px;
    margin: 10px 0;
}
.metric-item {
    flex: 1;
    background: #F4F6F8;
    border-radius: 3px;
    padding: 10px;
    text-align: center;
}
.metric-item .val { 
    font-size: 1.1rem; 
    font-weight: 700; 
    color: #1a3a5c; 
}
.metric-item .lbl { 
    font-size: 0.65rem; 
    color: #6B7A8D; 
    text-transform: uppercase; 
    letter-spacing: 0.6px; 
}

/* Dataframe styling */
[data-testid="stDataFrame"] {
    border: 1px solid #DDE3EA;
    border-radius: 4px;
}

/* Divider */
.gov-divider {
    border: none;
    border-top: 1px solid #DDE3EA;
    margin: 1.5rem 0;
}

/* Footer */
.gov-footer {
    background: #1a3a5c;
    color: #A8C4E0;
    text-align: center;
    padding: 14px;
    font-size: 0.72rem;
    letter-spacing: 0.5px;
    margin-top: 2rem;
    border-top: 3px solid #E8901A;
}
</style>
""", unsafe_allow_html=True)


# ── Data Loading ───────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("D:/pds_analytics/data/raw/shop_clustered.csv")
    df = df.dropna(subset=['latitude', 'longitude'])
    return df

shop_df = load_data()

# ── Cluster color map ──────────────────────────────────────────────────────────
CLUSTER_COLORS = {
    'Urban Portability Hub':     '#1a3a5c',
    'Underperforming Shop':      '#E74C3C',
    'Average Performing Shop':   '#27AE60',
    'Special/Depot Shop':        '#E8901A',
    'Low Volume Rural Shop':     '#7F8C8D',
}
CLUSTER_HEX = {
    'Urban Portability Hub':     '#1a3a5c',
    'Underperforming Shop':      '#E74C3C',
    'Average Performing Shop':   '#27AE60',
    'Special/Depot Shop':        '#E8901A',
    'Low Volume Rural Shop':     '#95A5A6',
}


# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="gov-header">
    <div>
        <p class="gov-header-title">Telangana PDS Analytics</p>
        <p class="gov-header-sub">Civil Supplies Department &nbsp;|&nbsp; Fair Price Shop Performance Monitor</p>
    </div>
    <div class="gov-badge">2023 – 2025</div>
</div>
""", unsafe_allow_html=True)


# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <p>PDS Analytics</p>
        <small>Shop Intelligence Platform</small>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Filters")

    districts = ['All Districts'] + sorted(shop_df['distName'].dropna().unique().tolist())
    selected_district = st.selectbox("District", districts)

    cluster_options = ['All Clusters'] + sorted(shop_df['cluster_label'].dropna().unique().tolist())
    selected_cluster = st.selectbox("Cluster Type", cluster_options)

    fps_status_options = ['All'] + sorted(shop_df['fpsStatus'].dropna().unique().tolist())
    selected_status = st.selectbox("Shop Status", fps_status_options)

    st.markdown("<hr style='border-color:#2d5278;margin:1.5rem 0'>", unsafe_allow_html=True)
    st.markdown("### Navigation")
    page = st.radio("", ["Overview", "Geospatial Map", "Shop Search", "Anomaly Report"], label_visibility="collapsed")


# ── Filter data ────────────────────────────────────────────────────────────────
filtered_df = shop_df.copy()
if selected_district != 'All Districts':
    filtered_df = filtered_df[filtered_df['distName'] == selected_district]
if selected_cluster != 'All Clusters':
    filtered_df = filtered_df[filtered_df['cluster_label'] == selected_cluster]
if selected_status != 'All':
    filtered_df = filtered_df[filtered_df['fpsStatus'] == selected_status]


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: OVERVIEW
# ══════════════════════════════════════════════════════════════════════════════
if page == "Overview":

    # KPI Cards
    total_shops     = len(filtered_df)
    anomalies       = len(filtered_df[filtered_df['dbscan_cluster'] == -1]) if 'dbscan_cluster' in filtered_df.columns else 0
    avg_utilization = filtered_df['utilization_ratio'].mean()
    avg_portability = filtered_df['portability_rate'].mean()
    underperforming = len(filtered_df[filtered_df['cluster_label'] == 'Underperforming Shop'])

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Total Shops</div>
            <div class="kpi-value">{total_shops:,}</div>
            <div class="kpi-delta">Active in selection</div>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Anomalies Flagged</div>
            <div class="kpi-value" style="color:#E74C3C">{anomalies:,}</div>
            <div class="kpi-delta-warn">DBSCAN noise points</div>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Avg Utilization</div>
            <div class="kpi-value">{avg_utilization:.2f}</div>
            <div class="kpi-delta">Trans / Ration Cards</div>
        </div>""", unsafe_allow_html=True)
    with c4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Avg Portability Rate</div>
            <div class="kpi-value">{avg_portability:.2f}</div>
            <div class="kpi-delta">Non-local traffic ratio</div>
        </div>""", unsafe_allow_html=True)
    with c5:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-label">Underperforming</div>
            <div class="kpi-value" style="color:#E8901A">{underperforming:,}</div>
            <div class="kpi-delta-warn">Require attention</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div class='gov-divider'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns([1.2, 1])

    with col1:
        st.markdown("<div class='section-header'>Cluster Distribution</div>", unsafe_allow_html=True)
        cluster_counts = filtered_df['cluster_label'].value_counts()
        fig, ax = plt.subplots(figsize=(7, 3.5))
        colors = [CLUSTER_COLORS.get(c, '#7F8C8D') for c in cluster_counts.index]
        bars = ax.barh(cluster_counts.index, cluster_counts.values, color=colors, height=0.55)
        ax.set_facecolor('#FAFBFC')
        fig.patch.set_facecolor('#FFFFFF')
        for bar, val in zip(bars, cluster_counts.values):
            ax.text(bar.get_width() + 20, bar.get_y() + bar.get_height()/2,
                    f'{val:,}', va='center', fontsize=8.5, color='#1a3a5c', fontweight='600')
        ax.set_xlabel('Number of Shops', fontsize=8, color='#6B7A8D')
        ax.tick_params(axis='y', labelsize=8.5, colors='#2C3E50')
        ax.tick_params(axis='x', labelsize=7.5, colors='#6B7A8D')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#DDE3EA')
        ax.spines['bottom'].set_color('#DDE3EA')
        ax.set_xlim(0, cluster_counts.max() * 1.18)
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

    with col2:
        st.markdown("<div class='section-header'>District-wise Shop Count</div>", unsafe_allow_html=True)
        dist_counts = filtered_df['distName'].value_counts().head(10)
        fig2, ax2 = plt.subplots(figsize=(5.5, 3.5))
        ax2.bar(range(len(dist_counts)), dist_counts.values, color='#1a3a5c', width=0.6)
        ax2.set_xticks(range(len(dist_counts)))
        ax2.set_xticklabels(dist_counts.index, rotation=45, ha='right', fontsize=7)
        ax2.set_facecolor('#FAFBFC')
        fig2.patch.set_facecolor('#FFFFFF')
        ax2.spines['top'].set_visible(False)
        ax2.spines['right'].set_visible(False)
        ax2.spines['left'].set_color('#DDE3EA')
        ax2.spines['bottom'].set_color('#DDE3EA')
        ax2.tick_params(axis='y', labelsize=7.5, colors='#6B7A8D')
        ax2.set_ylabel('Shops', fontsize=8, color='#6B7A8D')
        plt.tight_layout()
        st.pyplot(fig2)
        plt.close()

    st.markdown("<div class='gov-divider'></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-header'>Cluster Performance Summary</div>", unsafe_allow_html=True)
    features_show = ['cluster_label', 'avg_noOfTrans', 'avg_totalRcs',
                     'utilization_ratio', 'portability_rate', 'trans_volatility']
    profile = filtered_df.groupby('cluster_label')[
        ['avg_noOfTrans', 'avg_totalRcs', 'utilization_ratio', 'portability_rate', 'trans_volatility']
    ].mean().round(3).reset_index()
    profile.columns = ['Cluster', 'Avg Transactions', 'Avg Ration Cards',
                       'Utilization Ratio', 'Portability Rate', 'Transaction Volatility']
    st.dataframe(profile, use_container_width=True, hide_index=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: GEOSPATIAL MAP
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Geospatial Map":

    st.markdown("<div class='section-header'>Geospatial Shop Distribution — Cluster Heatmap</div>", unsafe_allow_html=True)

    map_df = filtered_df.dropna(subset=['latitude', 'longitude'])

    # Sample for performance
    if len(map_df) > 3000:
        map_df = map_df.sample(3000, random_state=42)
        st.markdown(f"<div class='info-box'>Displaying a sample of 3,000 shops for performance. Apply district filter to see all shops in a specific region.</div>", unsafe_allow_html=True)

    center_lat = map_df['latitude'].mean()
    center_lon = map_df['longitude'].mean()

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=7,
        tiles='CartoDB positron',
        prefer_canvas=True
    )

    for _, row in map_df.iterrows():
        color = CLUSTER_HEX.get(row['cluster_label'], '#7F8C8D')
        folium.CircleMarker(
            location=[row['latitude'], row['longitude']],
            radius=4,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.75,
            weight=0.5,
            popup=folium.Popup(
                f"""<div style='font-family:sans-serif;font-size:12px;min-width:160px'>
                    <b>Shop No:</b> {row['shopNo']}<br>
                    <b>District:</b> {row['distName']}<br>
                    <b>Cluster:</b> {row['cluster_label']}<br>
                    <b>Utilization:</b> {row['utilization_ratio']:.2f}<br>
                    <b>Portability Rate:</b> {row['portability_rate']:.2f}<br>
                    <b>Status:</b> {row['fpsStatus']}
                </div>""",
                max_width=220
            )
        ).add_to(m)

    # Legend
    legend_html = """
    <div style='position:fixed;bottom:30px;left:30px;z-index:9999;
                background:white;padding:12px 16px;border-radius:4px;
                border:1px solid #DDE3EA;box-shadow:0 2px 8px rgba(0,0,0,0.12);
                font-family:sans-serif;font-size:12px;'>
        <b style='color:#1a3a5c;'>Cluster Legend</b><br><br>
        <span style='color:#1a3a5c'>●</span> Urban Portability Hub<br>
        <span style='color:#E74C3C'>●</span> Underperforming Shop<br>
        <span style='color:#27AE60'>●</span> Average Performing Shop<br>
        <span style='color:#E8901A'>●</span> Special/Depot Shop<br>
        <span style='color:#95A5A6'>●</span> Low Volume Rural Shop
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))

    st_folium(m, width=None, height=560)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: SHOP SEARCH
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Shop Search":

    st.markdown("<div class='section-header'>Shop Performance Lookup</div>", unsafe_allow_html=True)
    st.markdown("<div class='info-box'>Enter a Shop Number to view its performance profile and compare it against its cluster average.</div>", unsafe_allow_html=True)

    shop_input = st.text_input("Enter Shop Number", placeholder="e.g. 1901001")

    if shop_input:
        try:
            shop_no = int(shop_input)
            result = shop_df[shop_df['shopNo'] == shop_no]

            if result.empty:
                st.markdown("<div class='warn-box'>No shop found with this number. Please verify and try again.</div>", unsafe_allow_html=True)
            else:
                row = result.iloc[0]
                cluster = row['cluster_label']
                cluster_avg = shop_df[shop_df['cluster_label'] == cluster]
                color = CLUSTER_COLORS.get(cluster, '#7F8C8D')

                st.markdown(f"""
                <div class="shop-profile">
                    <h4>Shop No. {shop_no} — {row['distName']}</h4>
                    <span class="cluster-badge" style="background:{color};color:white">{cluster}</span>
                    <br>
                    <b>Address:</b> {row.get('address', 'N/A')}<br>
                    <b>Status:</b> {row['fpsStatus']} &nbsp;|&nbsp; <b>Type:</b> {row['fpsType']}
                </div>
                """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("<div class='section-header'>Performance vs Cluster Average</div>", unsafe_allow_html=True)

                metrics = {
                    'Avg Transactions':   ('avg_noOfTrans', 0),
                    'Avg Ration Cards':   ('avg_totalRcs', 0),
                    'Utilization Ratio':  ('utilization_ratio', 3),
                    'Portability Rate':   ('portability_rate', 3),
                    'Transaction Gap':    ('transaction_gap', 0),
                    'Volatility':         ('trans_volatility', 2),
                }

                comparison_data = []
                for label, (col, dec) in metrics.items():
                    shop_val  = round(row[col], dec)
                    clust_val = round(cluster_avg[col].mean(), dec)
                    diff_pct  = ((shop_val - clust_val) / (abs(clust_val) + 1e-9)) * 100
                    comparison_data.append({
                        'Metric':          label,
                        'This Shop':       shop_val,
                        'Cluster Average': clust_val,
                        'Difference (%)':  f"{diff_pct:+.1f}%"
                    })

                comp_df = pd.DataFrame(comparison_data)
                st.dataframe(comp_df, use_container_width=True, hide_index=True)

                # Visual comparison
                fig, axes = plt.subplots(1, 3, figsize=(12, 3))
                fig.patch.set_facecolor('#FFFFFF')
                compare_cols = ['avg_noOfTrans', 'utilization_ratio', 'portability_rate']
                compare_labels = ['Avg Transactions', 'Utilization Ratio', 'Portability Rate']

                for i, (col, lbl) in enumerate(zip(compare_cols, compare_labels)):
                    axes[i].bar(['This Shop', 'Cluster Avg'],
                                [row[col], cluster_avg[col].mean()],
                                color=[color, '#DDE3EA'], width=0.5)
                    axes[i].set_title(lbl, fontsize=9, color='#1a3a5c', fontweight='600')
                    axes[i].set_facecolor('#FAFBFC')
                    axes[i].spines['top'].set_visible(False)
                    axes[i].spines['right'].set_visible(False)
                    axes[i].spines['left'].set_color('#DDE3EA')
                    axes[i].spines['bottom'].set_color('#DDE3EA')
                    axes[i].tick_params(labelsize=8, colors='#6B7A8D')

                plt.tight_layout()
                st.pyplot(fig)
                plt.close()

                if 'dbscan_cluster' in row and row['dbscan_cluster'] == -1:
                    st.markdown("<div class='warn-box'>⚠ This shop has been flagged as an anomaly by DBSCAN. Its transaction pattern deviates significantly from all cluster norms.</div>", unsafe_allow_html=True)

        except ValueError:
            st.markdown("<div class='warn-box'>Please enter a valid numeric Shop Number.</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE: ANOMALY REPORT
# ══════════════════════════════════════════════════════════════════════════════
elif page == "Anomaly Report":

    st.markdown("<div class='section-header'>Anomaly Detection Report — DBSCAN Flagged Shops</div>", unsafe_allow_html=True)

    if 'dbscan_cluster' not in shop_df.columns:
        st.markdown("<div class='warn-box'>DBSCAN cluster column not found. Please ensure the clustering notebook has been run and shop_clustered.csv contains the dbscan_cluster column.</div>", unsafe_allow_html=True)
    else:
        anomaly_df = filtered_df[filtered_df['dbscan_cluster'] == -1].copy()

        a1, a2, a3 = st.columns(3)
        with a1:
            st.markdown(f"""<div class="kpi-card">
                <div class="kpi-label">Total Anomalies</div>
                <div class="kpi-value" style="color:#E74C3C">{len(anomaly_df):,}</div>
                <div class="kpi-delta-warn">Flagged by DBSCAN</div>
            </div>""", unsafe_allow_html=True)
        with a2:
            top_dist = anomaly_df['distName'].value_counts().idxmax() if len(anomaly_df) > 0 else 'N/A'
            st.markdown(f"""<div class="kpi-card">
                <div class="kpi-label">Highest Risk District</div>
                <div class="kpi-value" style="font-size:1.2rem">{top_dist}</div>
                <div class="kpi-delta-warn">Most anomalies</div>
            </div>""", unsafe_allow_html=True)
        with a3:
            avg_util_anom = anomaly_df['utilization_ratio'].mean() if len(anomaly_df) > 0 else 0
            st.markdown(f"""<div class="kpi-card">
                <div class="kpi-label">Avg Utilization (Anomalies)</div>
                <div class="kpi-value">{avg_util_anom:.2f}</div>
                <div class="kpi-delta">vs {shop_df['utilization_ratio'].mean():.2f} overall</div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<div class='gov-divider'></div>", unsafe_allow_html=True)

        if len(anomaly_df) > 0:
            col1, col2 = st.columns([1, 1])

            with col1:
                st.markdown("<div class='section-header'>Anomalies by District</div>", unsafe_allow_html=True)
                dist_anom = anomaly_df['distName'].value_counts().head(10)
                fig, ax = plt.subplots(figsize=(6, 3.5))
                ax.barh(dist_anom.index, dist_anom.values, color='#E74C3C', height=0.55)
                ax.set_facecolor('#FAFBFC')
                fig.patch.set_facecolor('#FFFFFF')
                ax.spines['top'].set_visible(False)
                ax.spines['right'].set_visible(False)
                ax.spines['left'].set_color('#DDE3EA')
                ax.spines['bottom'].set_color('#DDE3EA')
                ax.tick_params(labelsize=8, colors='#6B7A8D')
                for bar, val in zip(ax.patches, dist_anom.values):
                    ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
                            str(val), va='center', fontsize=8, color='#E74C3C', fontweight='600')
                plt.tight_layout()
                st.pyplot(fig)
                plt.close()

            with col2:
                st.markdown("<div class='section-header'>Anomalies by Cluster Type</div>", unsafe_allow_html=True)
                clust_anom = anomaly_df['cluster_label'].value_counts()
                colors_pie = [CLUSTER_COLORS.get(c, '#7F8C8D') for c in clust_anom.index]
                fig2, ax2 = plt.subplots(figsize=(5, 3.5))
                wedges, texts, autotexts = ax2.pie(
                    clust_anom.values,
                    labels=clust_anom.index,
                    colors=colors_pie,
                    autopct='%1.1f%%',
                    startangle=90,
                    textprops={'fontsize': 7.5}
                )
                for at in autotexts:
                    at.set_fontsize(7.5)
                fig2.patch.set_facecolor('#FFFFFF')
                plt.tight_layout()
                st.pyplot(fig2)
                plt.close()

            st.markdown("<div class='section-header'>Flagged Shops Detail</div>", unsafe_allow_html=True)
            display_cols = ['shopNo', 'distName', 'cluster_label', 'fpsStatus',
                            'avg_noOfTrans', 'utilization_ratio', 'portability_rate', 'trans_volatility']
            display_cols = [c for c in display_cols if c in anomaly_df.columns]
            st.dataframe(
                anomaly_df[display_cols].rename(columns={
                    'shopNo': 'Shop No',
                    'distName': 'District',
                    'cluster_label': 'Cluster',
                    'fpsStatus': 'Status',
                    'avg_noOfTrans': 'Avg Transactions',
                    'utilization_ratio': 'Utilization',
                    'portability_rate': 'Portability Rate',
                    'trans_volatility': 'Volatility'
                }).round(3),
                use_container_width=True,
                hide_index=True
            )
        else:
            st.markdown("<div class='info-box'>No anomalies found for the current filter selection.</div>", unsafe_allow_html=True)


# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="gov-footer">
    Telangana State Civil Supplies Department &nbsp;|&nbsp; PDS Analytics Platform &nbsp;|&nbsp; Data: 2023–2025
</div>
""", unsafe_allow_html=True)