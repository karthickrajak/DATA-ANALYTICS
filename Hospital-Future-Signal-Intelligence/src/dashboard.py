import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="MediCore AI - Clinical Command Center",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================================
# COMPLETE DARK THEME CSS
# ============================================================
st.markdown(
    """<style>
html, body, .stApp {
    background-color: #060b11 !important;
    color: #e2f1f8 !important;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

.block-container {
    max-width: 1600px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

header[data-testid="stHeader"] {
    background: transparent !important;
}

section[data-testid="stSidebar"] {
    background-color: #03070c !important;
    border-right: 1px solid rgba(0, 233, 155, 0.12) !important;
}

div[data-testid="stSidebar"] .stButton > button {
    width: 100%;
    background-color: #0a141e;
    color: #8da2ad;
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 8px;
    text-align: left;
    padding: 8px 12px;
    font-weight: 500;
    transition: all 0.2s ease;
}

div[data-testid="stSidebar"] .stButton > button:hover {
    background-color: rgba(0, 233, 155, 0.1);
    color: #00e99b;
    border-color: rgba(0, 233, 155, 0.3);
}

.kpi-card {
    background: rgba(10, 20, 30, 0.75);
    border: 1px solid rgba(0, 233, 155, 0.15);
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
}

.kpi-title {
    font-size: 0.75rem;
    color: #607b88;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

.kpi-value {
    font-size: 2.1rem;
    font-weight: 800;
    color: #ffffff;
    margin: 6px 0;
}

.kpi-badge-green {
    color: #00e99b;
    font-size: 0.78rem;
    font-weight: 600;
}

.kpi-badge-alert {
    color: #ff5470;
    font-size: 0.78rem;
    font-weight: 600;
}

.heart-stage-card {
    background: radial-gradient(circle at 50% 50%, rgba(0,233,155,0.08) 0%, rgba(5,13,20,0.95) 75%);
    border: 1px solid rgba(0, 233, 155, 0.2);
    border-radius: 16px;
    position: relative;
    height: 290px;
    display: flex;
    justify-content: center;
    align-items: center;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
}

.heart-icon {
    font-size: 5.5rem;
    filter: drop-shadow(0 0 25px rgba(0, 233, 155, 0.45));
    animation: pulse 1.6s infinite ease-in-out;
    user-select: none;
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.08); }
}

.vital-box-left {
    position: absolute;
    top: 18px;
    left: 18px;
    text-align: left;
}

.vital-box-right {
    position: absolute;
    top: 18px;
    right: 18px;
    text-align: right;
}

.vital-item {
    background: rgba(3, 10, 16, 0.85);
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 8px 12px;
    border-radius: 8px;
    margin-bottom: 8px;
    min-width: 125px;
}

.vital-label {
    font-size: 0.65rem;
    color: #607b88;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.vital-val {
    font-size: 1.1rem;
    font-weight: 800;
    color: #00e99b;
}

.ai-card {
    background: rgba(10, 20, 30, 0.75);
    border: 1px solid rgba(0, 200, 255, 0.2);
    border-radius: 14px;
    padding: 18px;
    height: 290px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}

.ai-chat-bubble {
    background: rgba(0, 233, 155, 0.06);
    border-left: 3px solid #00e99b;
    border-radius: 6px;
    padding: 12px;
    font-size: 0.82rem;
    color: #b0d3e0;
    line-height: 1.5;
    margin-top: 10px;
}

.queue-container {
    background: rgba(10, 20, 30, 0.75);
    border: 1px solid rgba(0, 233, 155, 0.15);
    border-radius: 14px;
    padding: 14px 18px;
    height: 220px;
    overflow-y: auto;
}

.queue-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.05);
    font-size: 0.82rem;
}

.dot-red {
    height: 8px;
    width: 8px;
    background-color: #ff5470;
    border-radius: 50%;
    display: inline-block;
    margin-right: 6px;
}

.dot-orange {
    height: 8px;
    width: 8px;
    background-color: #ffaa00;
    border-radius: 50%;
    display: inline-block;
    margin-right: 6px;
}

.section-head {
    font-size: 1rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 12px;
}
</style>""",
    unsafe_allow_html=True,
)

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
with st.sidebar:
    st.markdown('<div style="color: #00e99b; font-size: 1.3rem; font-weight: 800; margin-bottom: 4px;">🫀 MediCore AI</div>', unsafe_allow_html=True)
    st.markdown('<div style="color: #607b88; font-size: 0.75rem; margin-bottom: 20px;">Clinical Command Center v2.4</div>', unsafe_allow_html=True)

    st.markdown('<div style="color: #607b88; font-size: 0.7rem; font-weight: 700; margin-bottom: 10px;">MAIN NAVIGATION</div>', unsafe_allow_html=True)
    st.button("🔹 Patient Overview")
    st.button("📊 Patient Intelligence")
    st.button("🫀 Clinical Monitoring")
    st.button("⚠️ Risk Prediction")
    st.button("🏥 Hospital Operations")

    st.markdown("<br><hr style='border-color: rgba(255,255,255,0.08);'><br>", unsafe_allow_html=True)
    
    st.markdown(
        """<div style="background: rgba(0, 233, 155, 0.05); border: 1px solid rgba(0, 233, 155, 0.15); padding: 12px; border-radius: 10px;">
<div style="color: #607b88; font-size: 0.7rem; font-weight: 700;">SYSTEM STATUS</div>
<div style="color: #00e99b; font-size: 0.85rem; font-weight: 700; margin-top: 4px;">● Online • Live</div>
<div style="color: #8da2ad; font-size: 0.75rem;">Updated Aug 25, 2026</div>
</div>""",
        unsafe_allow_html=True
    )

# ============================================================
# HEADER
# ============================================================
st.markdown('<div style="font-size: 1.6rem; font-weight: 800; color: #ffffff;">Good Morning, Dr. Sarah 👋</div>', unsafe_allow_html=True)
st.markdown('<div style="color: #607b88; font-size: 0.88rem; margin-bottom: 20px;">Here is what is happening at CityCare Hospital today.</div>', unsafe_allow_html=True)

# ============================================================
# TOP SECTION: METRICS, CENTRAL HEART MONITOR, AI DIAGNOSIS
# ============================================================
top_col1, top_col2, top_col3 = st.columns([1.1, 1.8, 1.1], gap="medium")

# --- Column 1: Patient Overview & Critical Alerts ---
with top_col1:
    st.markdown(
        """<div class="kpi-card" style="margin-bottom: 15px;">
<div class="kpi-title">PATIENT OVERVIEW <span style="color:#00e99b; float:right;">● LIVE</span></div>
<div class="kpi-value">1,248</div>
<div class="kpi-badge-green">↑ 12.5% from yesterday</div>
</div>
<div class="kpi-card">
<div class="kpi-title">CRITICAL ALERTS</div>
<div class="kpi-value" style="color: #ff5470;">7</div>
<div class="kpi-badge-alert">⚠️ Patients need immediate attention</div>
<div style="color: #00e99b; font-size: 0.78rem; font-weight: 600; margin-top: 8px; cursor: pointer;">View all alerts →</div>
</div>""",
        unsafe_allow_html=True,
    )

# --- Column 2: Holographic 3D Heart Monitor ---
with top_col2:
    st.markdown(
        """<div class="heart-stage-card">
<div class="vital-box-left">
<div class="vital-item">
<div class="vital-label">HEART RATE</div>
<div class="vital-val">72 <span style="font-size:0.7rem; color:#607b88;">bpm</span></div>
</div>
<div class="vital-item">
<div class="vital-label">BLOOD PRESSURE</div>
<div class="vital-val" style="color:#ffffff;">120/80 <span style="font-size:0.7rem; color:#607b88;">mmHg</span></div>
</div>
</div>
<div class="heart-icon">🫀</div>
<div class="vital-box-right">
<div class="vital-item">
<div class="vital-label">OXYGEN SATURATION</div>
<div class="vital-val">98% <span style="font-size:0.7rem; color:#607b88;">SpO₂</span></div>
</div>
<div class="vital-item">
<div class="vital-label">RESPIRATORY RATE</div>
<div class="vital-val" style="color:#ffffff;">18 <span style="font-size:0.7rem; color:#607b88;">br/min</span></div>
</div>
</div>
</div>""",
        unsafe_allow_html=True,
    )

# --- Column 3: AI Diagnosis Assistant ---
with top_col3:
    st.markdown(
        """<div class="ai-card">
<div>
<div class="kpi-title">AI DIAGNOSIS ASSISTANT</div>
<div style="font-size: 0.78rem; color: #607b88; margin-top: 6px;">Analyzing recent clinical labs and vitals for Patient ID: 774682</div>
<div class="ai-chat-bubble">
<strong>Analysis complete:</strong> The patient shows signs of early sepsis. Recommend close monitoring and protocol initiation.
</div>
</div>
<div>
<div class="vital-label" style="margin-bottom: 4px;">CONFIDENCE SCORE</div>
<div style="height: 6px; background: rgba(255,255,255,0.1); border-radius: 10px;">
<div style="height: 100%; width: 94%; background: #00e99b; border-radius: 10px;"></div>
</div>
</div>
</div>""",
        unsafe_allow_html=True,
    )

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# MIDDLE SECTION: LIVE VITALS TREND, EMERGENCY QUEUE, BED OCCUPANCY
# ============================================================
mid_col1, mid_col2, mid_col3 = st.columns([2, 1.2, 1], gap="medium")

# --- Column 1: Live Vitals Trend Plot ---
with mid_col1:
    st.markdown('<div class="section-head">Live Vitals Trend <span style="color:#00e99b; font-size:0.8rem;">● Live</span></div>', unsafe_allow_html=True)
    
    hours = ["00:00", "04:00", "08:00", "12:00", "16:00", "20:00", "24:00"]
    sys_bp = [142, 138, 145, 140, 150, 142, 144]
    heart_rate = [72, 75, 70, 82, 78, 76, 74]
    spo2 = [98, 97, 98, 96, 99, 98, 98]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=hours, y=sys_bp, mode='lines+markers', name='Systolic BP', line=dict(color='#00e99b', width=2)))
    fig.add_trace(go.Scatter(x=hours, y=heart_rate, mode='lines+markers', name='Heart Rate', line=dict(color='#00cfff', width=2)))
    fig.add_trace(go.Scatter(x=hours, y=spo2, mode='lines+markers', name='SpO2', line=dict(color='#ffaa00', width=2)))

    fig.update_layout(
        paper_bgcolor='rgba(10, 20, 30, 0.75)',
        plot_bgcolor='rgba(0, 0, 0, 0)',
        margin=dict(l=20, r=20, t=20, b=20),
        height=220,
        xaxis=dict(showgrid=False, color='#607b88'),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', color='#607b88'),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color='#8da2ad', size=11))
    )
    st.plotly_chart(fig, use_container_width=True)

# --- Column 2: Emergency Queue ---
with mid_col2:
    st.markdown('<div class="section-head">Emergency Queue</div>', unsafe_allow_html=True)
    st.markdown(
        """<div class="queue-container">
<div class="queue-row">
<div><span class="dot-red"></span><strong>Patient ID: 774400</strong><br><span style="color:#607b88; font-size:0.75rem;">Code: Red</span></div>
<div style="color:#00e99b; font-weight:700;">3 min</div>
</div>
<div class="queue-row">
<div><span class="dot-orange"></span><strong>Patient ID: 774842</strong><br><span style="color:#607b88; font-size:0.75rem;">Code: Orange</span></div>
<div style="color:#00e99b; font-weight:700;">8 min</div>
</div>
<div class="queue-row">
<div><span class="dot-orange"></span><strong>Patient ID: 774916</strong><br><span style="color:#607b88; font-size:0.75rem;">Code: Yellow</span></div>
<div style="color:#00e99b; font-weight:700;">15 min</div>
</div>
<div class="queue-row">
<div><span class="dot-orange"></span><strong>Patient ID: 774103</strong><br><span style="color:#607b88; font-size:0.75rem;">Code: Green</span></div>
<div style="color:#00e99b; font-weight:700;">28 min</div>
</div>
</div>""",
        unsafe_allow_html=True,
    )

# --- Column 3: Bed Occupancy Donut Chart ---
with mid_col3:
    st.markdown('<div class="section-head">Bed Occupancy</div>', unsafe_allow_html=True)
    
    fig_donut = go.Figure(data=[go.Pie(
        labels=['Occupied', 'Available'],
        values=[78, 22],
        hole=.7,
        marker_colors=['#00e99b', '#0a1d28'],
        textinfo='none'
    )])
    
    fig_donut.update_layout(
        paper_bgcolor='rgba(10, 20, 30, 0.75)',
        plot_bgcolor='rgba(0, 0, 0, 0)',
        margin=dict(l=10, r=10, t=10, b=10),
        height=220,
        showlegend=False,
        annotations=[dict(text='78%<br><span style="font-size:11px;color:#607b88;">Occupied</span>', x=0.5, y=0.5, font_size=18, font_color="#ffffff", showarrow=False)]
    )
    st.plotly_chart(fig_donut, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ============================================================
# BOTTOM SECTION: HOSPITAL OPERATIONS KPIS
# ============================================================
st.markdown('<div class="section-head">Hospital Operations</div>', unsafe_allow_html=True)

bot_col1, bot_col2, bot_col3, bot_col4, bot_col5 = st.columns(5)

with bot_col1:
    st.markdown(
        """<div class="kpi-card">
<div class="kpi-title">Surgeries Today</div>
<div class="kpi-value">24</div>
<div class="kpi-badge-green">↑ 8% vs yesterday</div>
</div>""",
        unsafe_allow_html=True,
    )

with bot_col2:
    st.markdown(
        """<div class="kpi-card">
<div class="kpi-title">Discharges</div>
<div class="kpi-value">18</div>
<div class="kpi-badge-green">↑ 12% vs yesterday</div>
</div>""",
        unsafe_allow_html=True,
    )

with bot_col3:
    st.markdown(
        """<div class="kpi-card">
<div class="kpi-title">Revenue Today</div>
<div class="kpi-value">$248K</div>
<div class="kpi-badge-green">↑ 9% vs yesterday</div>
</div>""",
        unsafe_allow_html=True,
    )

with bot_col4:
    st.markdown(
        """<div class="kpi-card">
<div class="kpi-title">Avg. Length of Stay</div>
<div class="kpi-value">4.2 <span style="font-size:1rem; font-weight:500; color:#607b88;">Days</span></div>
<div class="kpi-badge-green">↓ 6% vs yesterday</div>
</div>""",
        unsafe_allow_html=True,
    )

with bot_col5:
    st.markdown(
        """<div class="kpi-card">
<div class="kpi-title">Readmission Risk</div>
<div class="kpi-value" style="color:#ff5470;">21%</div>
<div class="kpi-badge-alert">High Risk Patients</div>
</div>""",
        unsafe_allow_html=True,
    )