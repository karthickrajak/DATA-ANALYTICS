import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Customer Voice Intelligence",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PATHS & DATA LOADING
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

@st.cache_data
def load_data():
    voice = pd.read_csv(DATA_DIR / "customer_voice_prioritized.csv")
    intelligence = pd.read_csv(DATA_DIR / "issue_intelligence.csv")
    trends = pd.read_csv(DATA_DIR / "customer_voice_trends.csv")
    voice["feedback_date"] = pd.to_datetime(voice["feedback_date"])
    return voice, intelligence, trends

voice, intelligence, trends = load_data()


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
    <style>
    .stApp {
        background:
            radial-gradient(circle at 10% 10%, rgba(220, 225, 240, 0.95), transparent 35%),
            radial-gradient(circle at 90% 20%, rgba(235, 230, 245, 0.95), transparent 35%),
            #f4f5f9;
    }
    .main .block-container {
        padding: 1.5rem 2.5rem 3rem 2.5rem;
        max-width: 1600px;
    }
    section[data-testid="stSidebar"] {
        background: rgba(248, 249, 252, 0.96);
        border-right: 1px solid rgba(0,0,0,0.05);
    }
    section[data-testid="stSidebar"] > div {
        padding-top: 2rem;
    }
    .sidebar-brand {
        padding: 10px 15px 30px 15px;
        font-size: 22px;
        font-weight: 800;
        color: #111318;
        letter-spacing: -0.5px;
    }
    .sidebar-brand span {
        display: inline-flex;
        width: 38px;
        height: 38px;
        border-radius: 13px;
        align-items: center;
        justify-content: center;
        background: #111318;
        color: white;
        margin-right: 10px;
        font-size: 18px;
    }
    .sidebar-section {
        font-size: 11px;
        font-weight: 700;
        color: #9a9da6;
        text-transform: uppercase;
        letter-spacing: 1px;
        padding: 0 15px 10px 15px;
    }
    .top-navigation {
        background: rgba(255,255,255,0.76);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.9);
        border-radius: 24px;
        padding: 13px 18px;
        display: flex;
        align-items: center;
        gap: 9px;
        box-shadow: 0 10px 35px rgba(40, 45, 65, 0.06);
        margin-bottom: 30px;
    }
    .brand-mark {
        width: 42px;
        height: 42px;
        border-radius: 14px;
        background: #111318;
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 15px;
        margin-right: 16px;
    }
    .nav-pill {
        padding: 11px 17px;
        border-radius: 15px;
        color: #7c7f88;
        font-size: 13px;
        font-weight: 600;
    }
    .nav-pill.active {
        background: #111318;
        color: white;
    }
    .nav-spacer { flex: 1; }
    .nav-circle {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        background: #f5f6f8;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-left: 5px;
        color: #555861;
    }
    .header-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 25px;
    }
    .page-title {
        font-size: 36px;
        font-weight: 800;
        letter-spacing: -1.5px;
        color: #111318;
        line-height: 1.1;
    }
    .page-subtitle {
        color: #858894;
        font-size: 14px;
        margin-top: 8px;
        max-width: 650px;
    }
    .date-pill {
        background: rgba(255,255,255,0.9);
        border: 1px solid #e8e9ee;
        padding: 13px 20px;
        border-radius: 18px;
        color: #4e515a;
        font-size: 13px;
        font-weight: 600;
        box-shadow: 0 7px 20px rgba(30,30,50,0.04);
    }
    .customer-panel {
        background: rgba(255,255,255,0.82);
        backdrop-filter: blur(20px);
        border-radius: 28px;
        padding: 20px 25px;
        border: 1px solid rgba(255,255,255,0.95);
        box-shadow: 0 15px 40px rgba(30,35,55,0.07);
        display: flex;
        align-items: center;
        margin-bottom: 25px;
    }
    .customer-avatar {
        width: 58px;
        height: 58px;
        border-radius: 20px;
        background: #111318;
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 17px;
        margin-right: 16px;
    }
    .customer-name { font-size: 16px; font-weight: 750; color: #16171c; }
    .customer-description { color: #92949d; font-size: 12px; margin-top: 4px; }
    .mini-stat {
        min-width: 105px;
        padding-left: 22px;
        margin-left: 20px;
        border-left: 1px solid #e6e7eb;
    }
    .mini-value { font-size: 18px; font-weight: 800; color: #16171c; }
    .mini-label { font-size: 11px; color: #999ba4; margin-top: 4px; }
    .section-heading {
        font-size: 21px;
        font-weight: 800;
        color: #15161b;
        letter-spacing: -0.5px;
        margin-top: 35px;
    }
    .section-description {
        font-size: 12px;
        color: #94969f;
        margin-top: 3px;
        margin-bottom: 18px;
    }
    .journey-wrapper {
        background: rgba(255,255,255,0.70);
        border-radius: 32px;
        padding: 30px;
        border: 1px solid rgba(255,255,255,0.9);
        box-shadow: 0 18px 50px rgba(30,35,55,0.07);
        margin-top: 10px;
        margin-bottom: 35px;
    }
    .journey-line {
        height: 3px;
        background: linear-gradient(90deg, #21c978, #f3c530, #ef5350, #ef5350, #ef5350);
        margin: 54px 7% -70px 7%;
        border-radius: 20px;
        opacity: 0.35;
    }
    .stage-card {
        background: rgba(248,249,252,0.88);
        border: 1px solid #eaebef;
        border-radius: 24px;
        padding: 22px 18px 18px 18px;
        min-height: 330px;
        position: relative;
        box-shadow: 0 8px 22px rgba(25,30,50,0.035);
    }
    .stage-number {
        font-size: 10px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        color: #9b9da6;
    }
    .stage-title { font-size: 20px; font-weight: 800; color: #15161b; margin-top: 7px; }
    .stage-icon {
        width: 58px;
        height: 58px;
        border-radius: 50%;
        background: white;
        border: 7px solid #edf8f1;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 23px;
        margin: 25px auto 20px auto;
        position: relative;
        z-index: 2;
    }
    .stage-score {
        background: white;
        border-radius: 18px;
        padding: 13px 14px;
        box-shadow: 0 6px 18px rgba(20,25,45,0.045);
    }
    .score-row {
        display: flex;
        justify-content: space-between;
        color: #747780;
        font-size: 11px;
        padding: 5px 0;
    }
    .score-value { font-weight: 800; color: #17181d; }
    .status-card { margin-top: 14px; padding: 12px 13px; border-radius: 15px; background: white; }
    .status-title { font-size: 12px; font-weight: 800; }
    .status-description { font-size: 10px; color: #989aa3; margin-top: 3px; }
    .status-green { border-top: 3px solid #20c978; }
    .status-yellow { border-top: 3px solid #f1c232; }
    .status-red { border-top: 3px solid #ed5b57; }
    .metric-card {
        background: rgba(255,255,255,0.88);
        border: 1px solid rgba(255,255,255,0.95);
        border-radius: 24px;
        padding: 20px;
        min-height: 125px;
        box-shadow: 0 10px 30px rgba(25,30,50,0.055);
    }
    .metric-label { font-size: 11px; color: #92949e; font-weight: 650; }
    .metric-value { font-size: 30px; font-weight: 850; color: #14151a; margin-top: 8px; letter-spacing: -1px; }
    .metric-foot { font-size: 10px; color: #999ba4; margin-top: 5px; }
    .chart-card {
        background: rgba(255,255,255,0.88);
        border-radius: 26px;
        border: 1px solid rgba(255,255,255,0.95);
        padding: 12px;
        box-shadow: 0 10px 30px rgba(25,30,50,0.05);
    }
    div[data-testid="stMetric"] { background: transparent; }
    div[data-testid="stDataFrame"] { border-radius: 18px; overflow: hidden; }
    button[kind="secondary"] { border-radius: 12px; }
    </style>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand">
            <span>CV</span> Voice AI
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">Intelligence</div>', unsafe_allow_html=True)
    st.radio(
        "Navigation",
        ["Voice Overview", "Touchpoints", "Issues", "Segments", "Trends", "Reports"],
        label_visibility="collapsed"
    )

    st.markdown('<br><div class="sidebar-section">Filters</div>', unsafe_allow_html=True)
    selected_region = st.multiselect("Region", sorted(voice["region"].unique()), default=sorted(voice["region"].unique()))
    selected_product = st.multiselect("Product", sorted(voice["product"].unique()), default=sorted(voice["product"].unique()))
    selected_segment = st.multiselect("Customer Segment", sorted(voice["customer_segment"].unique()), default=sorted(voice["customer_segment"].unique()))


# ============================================================
# APPLY FILTERS & METRICS
# ============================================================

filtered_voice = voice[
    voice["region"].isin(selected_region) &
    voice["product"].isin(selected_product) &
    voice["customer_segment"].isin(selected_segment)
].copy()

total_feedback = len(filtered_voice)
unique_customers = filtered_voice["customer_id"].nunique()
average_rating = filtered_voice["rating"].mean() if total_feedback > 0 else 0
negative_feedback = filtered_voice["final_sentiment"].eq("Negative").sum()
negative_rate = (negative_feedback / total_feedback * 100) if total_feedback > 0 else 0
critical_feedback = filtered_voice["priority_level"].eq("Critical").sum()
high_critical = filtered_voice[filtered_voice["priority_level"].isin(["High", "Critical"])].shape[0]
average_priority = filtered_voice["priority_score"].mean() if total_feedback > 0 else 0
critical_rate = (critical_feedback / total_feedback * 100) if total_feedback > 0 else 0


# ============================================================
# TOP RISK
# ============================================================

risk_data = filtered_voice.groupby("issue_category").agg(
    feedback_count=("feedback_id", "count"),
    negative_feedback=("final_sentiment", lambda x: (x == "Negative").sum()),
    critical_feedback=("priority_level", lambda x: (x == "Critical").sum()),
    average_rating=("rating", "mean"),
    average_priority=("priority_score", "mean")
).reset_index()

risk_data["negative_rate"] = (risk_data["negative_feedback"] / risk_data["feedback_count"] * 100)
risk_data["critical_rate"] = (risk_data["critical_feedback"] / risk_data["feedback_count"] * 100)
risk_data["risk_score"] = (risk_data["negative_rate"] * 0.45 + risk_data["critical_rate"] * 0.45 + (5 - risk_data["average_rating"]) * 2)
risk_data = risk_data.sort_values("risk_score", ascending=False)

top_risk_issue = risk_data.iloc[0]["issue_category"] if len(risk_data) > 0 else "N/A"
top_risk_score = risk_data.iloc[0]["risk_score"] if len(risk_data) > 0 else 0


# ============================================================
# TOP NAVIGATION & PAGE HEADER
# ============================================================

st.markdown("""
    <div class="top-navigation">
        <div class="brand-mark">CV</div>
        <div class="nav-pill active">Voice Overview</div>
        <div class="nav-pill">Touchpoints</div>
        <div class="nav-pill">Issues</div>
        <div class="nav-pill">Segments</div>
        <div class="nav-pill">Trends</div>
        <div class="nav-pill">Reports</div>
        <div class="nav-spacer"></div>
        <div class="nav-circle">⚙</div>
        <div class="nav-circle">?</div>
    </div>
""", unsafe_allow_html=True)

st.markdown("""
    <div class="header-row">
        <div>
            <div class="page-title">Customer Voice Overview</div>
            <div class="page-subtitle">Understand what customers are saying, why they are saying it and what requires action.</div>
        </div>
        <div class="date-pill">◷ &nbsp; January 2026 — August 2026</div>
    </div>
""", unsafe_allow_html=True)


# ============================================================
# CUSTOMER HEADER
# ============================================================

st.markdown(f"""
    <div class="customer-panel">
        <div class="customer-avatar">CV</div>
        <div>
            <div class="customer-name">Customer Voice Intelligence</div>
            <div class="customer-description">Live analytical view of customer feedback</div>
        </div>
        <div style="flex:1;"></div>
        <div class="mini-stat">
            <div class="mini-value">{total_feedback:,}</div>
            <div class="mini-label">Feedback</div>
        </div>
        <div class="mini-stat">
            <div class="mini-value">{unique_customers:,}</div>
            <div class="mini-label">Customers</div>
        </div>
        <div class="mini-stat">
            <div class="mini-value">{average_rating:.2f}</div>
            <div class="mini-label">Avg Rating</div>
        </div>
        <div class="mini-stat">
            <div class="mini-value">{critical_feedback:,}</div>
            <div class="mini-label">Critical</div>
        </div>
    </div>
""", unsafe_allow_html=True)


# ============================================================
# KPI ROW
# ============================================================

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOTAL CUSTOMER FEEDBACK</div>
            <div class="metric-value">{total_feedback:,}</div>
            <div class="metric-foot">Across all selected touchpoints</div>
        </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">NEGATIVE RATE</div>
            <div class="metric-value">{negative_rate:.1f}%</div>
            <div class="metric-foot">{negative_feedback:,} negative feedback records</div>
        </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">HIGH + CRITICAL</div>
            <div class="metric-value">{high_critical:,}</div>
            <div class="metric-foot">Feedback requiring attention</div>
        </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">TOP BUSINESS RISK</div>
            <div class="metric-value">{top_risk_issue}</div>
            <div class="metric-foot">Risk score {top_risk_score:.1f}</div>
        </div>
    """, unsafe_allow_html=True)


# ============================================================
# CUSTOMER VOICE JOURNEY
# ============================================================

st.markdown("""
    <div class="section-heading">Customer Voice Intelligence Journey</div>
    <div class="section-description">From raw customer feedback to business action</div>
""", unsafe_allow_html=True)

sentiment_counts = filtered_voice["final_sentiment"].value_counts()
positive_pct = (sentiment_counts.get("Positive", 0) / total_feedback * 100) if total_feedback > 0 else 0
negative_pct = (sentiment_counts.get("Negative", 0) / total_feedback * 100) if total_feedback > 0 else 0
neutral_pct = (sentiment_counts.get("Neutral", 0) / total_feedback * 100) if total_feedback > 0 else 0
issue_count = filtered_voice[filtered_voice["issue_category"] != "Other"]["issue_category"].nunique()

st.markdown(f"""
    <div class="journey-wrapper">
        <div class="journey-line"></div>
        <div style="display:grid; grid-template-columns: repeat(5, 1fr); gap:14px;">
            <div class="stage-card">
                <div class="stage-number">Intelligence Stage 1</div>
                <div class="stage-title">Feedback</div>
                <div class="stage-icon">💬</div>
                <div class="stage-score">
                    <div class="score-row">Volume <span class="score-value">{total_feedback:,}</span></div>
                    <div class="score-row">Customers <span class="score-value">{unique_customers:,}</span></div>
                    <div class="score-row">Channels <span class="score-value">{filtered_voice["channel"].nunique()}</span></div>
                </div>
                <div class="status-card status-green">
                    <div class="status-title">✓ Voice Captured</div>
                    <div class="status-description">Customer feedback collected</div>
                </div>
            </div>
            <div class="stage-card">
                <div class="stage-number">Intelligence Stage 2</div>
                <div class="stage-title">Sentiment</div>
                <div class="stage-icon">😊</div>
                <div class="stage-score">
                    <div class="score-row">Positive <span class="score-value">{positive_pct:.1f}%</span></div>
                    <div class="score-row">Negative <span class="score-value">{negative_pct:.1f}%</span></div>
                    <div class="score-row">Neutral <span class="score-value">{neutral_pct:.1f}%</span></div>
                </div>
                <div class="status-card status-yellow">
                    <div class="status-title">◐ Sentiment Detected</div>
                    <div class="status-description">Customer emotions identified</div>
                </div>
            </div>
            <div class="stage-card">
                <div class="stage-number">Intelligence Stage 3</div>
                <div class="stage-title">Issues</div>
                <div class="stage-icon">⚠️</div>
                <div class="stage-score">
                    <div class="score-row">Issue Types <span class="score-value">{issue_count}</span></div>
                    <div class="score-row">Top Issue <span class="score-value">{top_risk_issue}</span></div>
                    <div class="score-row">Negative <span class="score-value">{negative_feedback:,}</span></div>
                </div>
                <div class="status-card status-red">
                    <div class="status-title">! Issues Detected</div>
                    <div class="status-description">Customer pain points identified</div>
                </div>
            </div>
            <div class="stage-card">
                <div class="stage-number">Intelligence Stage 4</div>
                <div class="stage-title">Priority</div>
                <div class="stage-icon">🎯</div>
                <div class="stage-score">
                    <div class="score-row">Avg Priority <span class="score-value">{average_priority:.1f}</span></div>
                    <div class="score-row">High + Critical <span class="score-value">{high_critical:,}</span></div>
                    <div class="score-row">Critical Rate <span class="score-value">{critical_rate:.1f}%</span></div>
                </div>
                <div class="status-card status-red">
                    <div class="status-title">! Action Required</div>
                    <div class="status-description">High-impact feedback prioritized</div>
                </div>
            </div>
            <div class="stage-card">
                <div class="stage-number">Intelligence Stage 5</div>
                <div class="stage-title">Risk</div>
                <div class="stage-icon">🔥</div>
                <div class="stage-score">
                    <div class="score-row">Risk Score <span class="score-value">{top_risk_score:.1f}</span></div>
                    <div class="score-row">Top Risk <span class="score-value">{top_risk_issue}</span></div>
                    <div class="score-row">Critical <span class="score-value">{critical_feedback:,}</span></div>
                </div>
                <div class="status-card status-red">
                    <div class="status-title">! Business Risk</div>
                    <div class="status-description">Immediate business attention required</div>
                </div>
            </div>
        </div>
    </div>
""", unsafe_allow_html=True)


# ============================================================
# ANALYTICS SECTION & CHARTS
# ============================================================

st.markdown("""
    <div class="section-heading">Voice Analytics</div>
    <div class="section-description">Explore customer sentiment, issue severity and feedback movement</div>
""", unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    sentiment_df = filtered_voice["final_sentiment"].value_counts().reset_index()
    sentiment_df.columns = ["sentiment", "count"]
    fig_sentiment = px.pie(sentiment_df, names="sentiment", values="count", hole=0.62)
    fig_sentiment.update_layout(
        title="Customer Sentiment",
        title_font_size=17,
        title_font_color="#15161b",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=55, b=10),
        legend=dict(orientation="h", y=-0.08)
    )

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.plotly_chart(fig_sentiment, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)

with chart_col2:
    risk_chart = risk_data.copy()
    fig_risk = px.bar(risk_chart, x="issue_category", y="risk_score", text="risk_score")
    fig_risk.update_traces(texttemplate="%{text:.1f}", textposition="outside")
    fig_risk.update_layout(
        title="Issue Risk Score",
        title_font_size=17,
        title_font_color="#15161b",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=55, b=10)
    )

    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.plotly_chart(fig_risk, use_container_width=True, config={"displayModeBar": False})
    st.markdown('</div>', unsafe_allow_html=True)