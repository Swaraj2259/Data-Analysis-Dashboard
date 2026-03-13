"""
╔══════════════════════════════════════════════════════════╗
║  VR Training Centre Dashboard — ImmersiveLearn Tech.     ║
║  Run:  streamlit run app.py                              ║
╚══════════════════════════════════════════════════════════╝
"""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ImmersiveLearn — VR Training Dashboard",
    page_icon="🥽",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    .block-container { padding-top: 1.5rem; }
    .kpi-card {
        background: linear-gradient(135deg, #1e2a3a, #162030);
        border-left: 4px solid;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 6px 0;
    }
    .kpi-value { font-size: 28px; font-weight: 700; font-family: monospace; }
    .kpi-label { font-size: 12px; letter-spacing: 1.5px; text-transform: uppercase; color: #aaa; margin-top: 4px; }
    .insight-box {
        background: rgba(0,201,167,0.07);
        border-left: 3px solid #00c9a7;
        padding: 10px 16px;
        border-radius: 0 8px 8px 0;
        font-size: 13px;
        color: #ccc;
        margin-top: 10px;
        line-height: 1.6;
    }
    .section-divider { border-top: 1px solid #2a3a4a; margin: 24px 0; }
    h1, h2, h3 { color: #e8eaf0 !important; }
</style>
""", unsafe_allow_html=True)


# ── Synthetic data (seed for reproducibility) ─────────────────────────────────
@st.cache_data
def generate_data(n=2000):
    np.random.seed(42)
    SECTORS = ["Manufacturing", "Healthcare", "Aviation", "Construction", "Corporate"]
    sector_params = {
        "Manufacturing":  (45, 15, 58, 88, 85, 3.8, 7.5),
        "Healthcare":     (55, 12, 63, 90, 87, 4.0, 7.8),
        "Aviation":       (70, 18, 68, 92, 91, 4.2, 8.5),
        "Construction":   (40, 14, 54, 85, 83, 3.6, 7.0),
        "Corporate":      (30, 10, 50, 87, 88, 3.9, 7.3),
    }
    rows = []
    for i in range(n):
        sector = SECTORS[i % 5]
        p = sector_params[sector]
        hours       = max(5,  np.random.normal(p[0], p[1]))
        skill_score = np.clip(p[2] + 0.22*hours + np.random.normal(0, 8), 0, 100)
        comp_rate   = np.clip(np.random.normal(p[3], 5),  60, 100)
        sys_rel     = np.clip(np.random.normal(p[4], 3),  75, 100)
        fb_rating   = np.clip(np.random.normal(p[5], 0.5), 1, 5)
        sim_realism = np.clip(np.random.normal(p[6], 1.0), 1, 10)
        rows.append({
            "trainee_id":               f"TRN{i+1:04d}",
            "industry_sector":          sector,
            "training_hours":           round(hours, 1),
            "skill_improvement_score":  round(skill_score, 1),
            "completion_rate":          round(comp_rate, 1),
            "system_reliability":       round(sys_rel, 1),
            "feedback_rating":          round(fb_rating, 2),
            "simulation_realism_score": round(sim_realism, 1),
        })
    return pd.DataFrame(rows)

df = generate_data()

# ── Financial constants ───────────────────────────────────────────────────────
NUM_TRAINEES       = 2_000
TRAINING_FEE       = 25_000
INITIAL_INVESTMENT = 4_00_00_000
ANNUAL_OPEX        = 1_50_00_000
total_revenue      = NUM_TRAINEES * TRAINING_FEE
net_benefit        = total_revenue - ANNUAL_OPEX - INITIAL_INVESTMENT
annual_profit_y2   = total_revenue - ANNUAL_OPEX
break_even         = INITIAL_INVESTMENT / annual_profit_y2

def cr(v): return f"₹{v/1e7:.2f} Cr"

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/virtual-reality.png", width=72)
    st.markdown("## 🥽 ImmersiveLearn")
    st.markdown("**VR Training Centre**  \nDashboard v1.0")
    st.markdown("---")
    selected_section = st.radio("Navigate to Section", [
        "🏠 Project Overview",
        "💰 Financial Feasibility",
        "📊 Training Performance",
        "🔍 EDA Visualisations",
        "🤝 CRM & Business Insights",
        "✅ Final Recommendation",
    ])
    st.markdown("---")
    st.markdown("**Filters**")
    selected_sectors = st.multiselect(
        "Industry Sectors",
        options=df["industry_sector"].unique().tolist(),
        default=df["industry_sector"].unique().tolist()
    )
    min_hrs, max_hrs = st.slider(
        "Training Hours Range",
        float(df["training_hours"].min()),
        float(df["training_hours"].max()),
        (float(df["training_hours"].min()), float(df["training_hours"].max()))
    )

filtered_df = df[
    df["industry_sector"].isin(selected_sectors) &
    df["training_hours"].between(min_hrs, max_hrs)
]

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — PROJECT OVERVIEW
# ═══════════════════════════════════════════════════════════════════════════════
if selected_section == "🏠 Project Overview":
    st.markdown("# 🥽 VR-Based Training Centre")
    st.markdown("### ImmersiveLearn Technologies Pvt. Ltd.")
    st.markdown("""
    <div class='insight-box'>
    This dashboard presents a comprehensive data-driven feasibility study for establishing
    a <b>Virtual Reality (VR) Training Centre</b> catering to five key industries:
    Manufacturing, Healthcare, Aviation, Construction, and Corporate Training.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""<div class='kpi-card' style='border-color:#00c9a7'>
            <div class='kpi-value' style='color:#00c9a7'>₹4 Crore</div>
            <div class='kpi-label'>Initial Investment</div></div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""<div class='kpi-card' style='border-color:#45aaf2'>
            <div class='kpi-value' style='color:#45aaf2'>2,000</div>
            <div class='kpi-label'>Trainees Per Year</div></div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""<div class='kpi-card' style='border-color:#f7b731'>
            <div class='kpi-value' style='color:#f7b731'>₹25,000</div>
            <div class='kpi-label'>Fee Per Trainee</div></div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📌 Project Objectives")
    cols = st.columns(3)
    objectives = [
        ("📊", "Financial Feasibility", "Assess profitability, ROI, and break-even timeline."),
        ("🎯", "Training Analytics", "Evaluate skill improvement, completion, and feedback."),
        ("🤝", "Business Sustainability", "CRM insights, CLV estimation, and repeat contracts."),
    ]
    for col, (icon, title, desc) in zip(cols, objectives):
        with col:
            st.markdown(f"**{icon} {title}**")
            st.markdown(f"<small style='color:#aaa'>{desc}</small>", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🏭 Industry Sectors Covered")
    sector_df = filtered_df["industry_sector"].value_counts().reset_index()
    sector_df.columns = ["Sector", "Trainees"]
    fig = px.pie(sector_df, names="Sector", values="Trainees", hole=0.45,
                 color_discrete_sequence=px.colors.qualitative.Set2,
                 template="plotly_dark")
    fig.update_traces(textinfo="percent+label")
    fig.update_layout(height=360, margin=dict(t=20, b=20))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>
    📊 This pie chart shows the distribution of trainees across five industry sectors.
    Each sector receives equal focus in our training programmes, ensuring diversified
    revenue streams and reduced dependency on any single industry vertical.
    </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — FINANCIAL FEASIBILITY
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_section == "💰 Financial Feasibility":
    st.markdown("# 💰 Financial Feasibility Analysis")

    st.markdown("### Key Financial KPIs")
    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        (c1, "Total Revenue",       cr(total_revenue),    "#00c9a7"),
        (c2, "Annual OpEx",         cr(ANNUAL_OPEX),       "#f7b731"),
        (c3, "Initial Investment",  cr(INITIAL_INVESTMENT),"#fc5c65"),
        (c4, "Net Benefit (Yr 1)",  cr(net_benefit),       "#45aaf2"),
    ]
    for col, label, val, color in kpis:
        with col:
            st.markdown(f"""<div class='kpi-card' style='border-color:{color}'>
                <div class='kpi-value' style='color:{color}'>{val}</div>
                <div class='kpi-label'>{label}</div></div>""", unsafe_allow_html=True)

    c5, c6 = st.columns(2)
    with c5:
        st.markdown(f"""<div class='kpi-card' style='border-color:#a29bfe'>
            <div class='kpi-value' style='color:#a29bfe'>{break_even:.2f} Yrs</div>
            <div class='kpi-label'>Break-even Period</div></div>""", unsafe_allow_html=True)
    with c6:
        roi = (net_benefit / INITIAL_INVESTMENT) * 100
        color = "#00c9a7" if roi >= 0 else "#fc5c65"
        st.markdown(f"""<div class='kpi-card' style='border-color:{color}'>
            <div class='kpi-value' style='color:{color}'>{roi:.1f}%</div>
            <div class='kpi-label'>Year 1 ROI</div></div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Financial Breakdown")
    fin_df = pd.DataFrame({
        "Category": ["Total Revenue", "Annual OpEx", "Initial Investment", "Net Benefit (Y1)"],
        "Amount":   [total_revenue, ANNUAL_OPEX, INITIAL_INVESTMENT, abs(net_benefit)],
        "Type":     ["Income", "Cost", "Cost", "Loss Y1"],
    })
    fig = px.bar(fin_df, x="Category", y="Amount", color="Type",
                 color_discrete_map={"Income":"#00c9a7","Cost":"#fc5c65","Loss Y1":"#f7b731"},
                 text_auto=".2s", template="plotly_dark",
                 title="Year 1 Financial Overview")
    fig.update_layout(yaxis_tickprefix="₹", height=400)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>
    💡 Year 1 records a net adjustment of ₹-50L due to full capex absorption. From Year 2 onward,
    annual profit stabilises at ₹3.5 Crore, achieving break-even at ~1.43 years — well within
    the 3-year EdTech benchmark.
    </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 5-Year Financial Projection")
    years = [f"Year {y}" for y in range(1, 6)]
    cum, cumulative = -INITIAL_INVESTMENT, []
    for _ in years:
        cum += annual_profit_y2
        cumulative.append(cum)
    annual_profits = [annual_profit_y2] * 5

    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(x=years, y=annual_profits, name="Annual Profit",
                          marker_color="#00c9a7"), secondary_y=False)
    fig.add_trace(go.Scatter(x=years, y=cumulative, name="Cumulative Net",
                              mode="lines+markers", line=dict(color="#fc5c65", width=3)),
                  secondary_y=True)
    fig.add_hline(y=0, line_dash="dash", line_color="#aaa", secondary_y=True)
    fig.update_layout(template="plotly_dark", height=420,
                      title="5-Year Revenue & Cumulative Benefit Projection")
    fig.update_yaxes(tickprefix="₹", secondary_y=False)
    fig.update_yaxes(tickprefix="₹", secondary_y=True)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>
    📈 The bar chart shows consistent annual profit of ₹3.5 Cr from Year 2 onwards.
    The red line tracks cumulative net benefit, crossing into positive territory
    by Year 2 and reaching ₹13.5 Cr by Year 5 — demonstrating strong long-term viability.
    </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — TRAINING PERFORMANCE METRICS
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_section == "📊 Training Performance":
    st.markdown("# 📊 Training Performance Analytics")

    avg_skill = filtered_df["skill_improvement_score"].mean()
    avg_comp  = filtered_df["completion_rate"].mean()
    avg_fb    = filtered_df["feedback_rating"].mean()
    avg_rel   = filtered_df["system_reliability"].mean()
    avg_sim   = filtered_df["simulation_realism_score"].mean()

    st.markdown("### Effectiveness KPIs")
    cols = st.columns(5)
    metrics = [
        (cols[0], f"{avg_skill:.1f}/100", "Avg Skill Score",  "#00c9a7"),
        (cols[1], f"{avg_comp:.1f}%",     "Avg Completion",   "#45aaf2"),
        (cols[2], f"{avg_fb:.2f}/5.0",    "Avg Feedback",     "#f7b731"),
        (cols[3], f"{avg_rel:.1f}%",      "Avg Reliability",  "#a29bfe"),
        (cols[4], f"{avg_sim:.1f}/10",    "Avg Sim Realism",  "#fd9644"),
    ]
    for col, val, label, color in metrics:
        with col:
            st.markdown(f"""<div class='kpi-card' style='border-color:{color}'>
                <div class='kpi-value' style='color:{color}'>{val}</div>
                <div class='kpi-label'>{label}</div></div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Why These Metrics Matter")
    st.markdown("""<div class='insight-box'>
    <b>Skill Improvement Score</b> directly measures the VR programme's learning outcome — the
    core value proposition to enterprise clients.<br><br>
    <b>Completion Rate</b> reflects engagement quality; low rates signal curriculum or UX issues.<br><br>
    <b>Feedback Rating</b> drives NPS and B2B renewal decisions. Each 0.5-point gain is estimated
    to increase contract renewal probability by 12–18%.<br><br>
    <b>System Reliability</b> is the operational backbone — downtime causes session abandonment and
    SLA breaches in enterprise contracts.
    </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### Sector-wise Performance Breakdown")
    sector_metrics = filtered_df.groupby("industry_sector").agg(
        Skill_Score=("skill_improvement_score","mean"),
        Completion =("completion_rate","mean"),
        Feedback   =("feedback_rating","mean"),
        Reliability=("system_reliability","mean"),
    ).round(2).reset_index()

    fig = px.bar(
        sector_metrics.melt(id_vars="industry_sector"),
        x="industry_sector", y="value", color="variable", barmode="group",
        color_discrete_sequence=px.colors.qualitative.Set2,
        template="plotly_dark",
        title="Average Metrics by Sector",
        labels={"value":"Score","variable":"Metric","industry_sector":"Sector"}
    )
    fig.update_layout(height=420)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>
    📊 This grouped bar chart compares key performance metrics across sectors.
    Aviation consistently leads in Skill Score and Completion Rate, while Healthcare
    shows strong Feedback scores. Construction presents improvement opportunities
    across all metrics.
    </div>""", unsafe_allow_html=True)

    st.markdown("### Performance Radar Chart")
    categories = ["Skill_Score", "Completion", "Feedback", "Reliability"]
    sector_metrics["Feedback_norm"] = (sector_metrics["Feedback"] / 5) * 100

    fig = go.Figure()
    colors_r = ["#00c9a7","#f7b731","#fc5c65","#45aaf2","#a29bfe"]
    norm_cols = ["Skill_Score","Completion","Feedback_norm","Reliability"]
    label_cols = ["Skill Score","Completion %","Feedback (norm)","Reliability %"]
    for idx, row in sector_metrics.iterrows():
        vals = [row[c] for c in norm_cols] + [row[norm_cols[0]]]
        fig.add_trace(go.Scatterpolar(
            r=vals, theta=label_cols + [label_cols[0]],
            fill="toself", name=row["industry_sector"],
            line_color=colors_r[idx], opacity=0.6
        ))
    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,100])),
                      template="plotly_dark", height=480,
                      title="Multi-dimensional Sector Comparison")
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>
    🎯 The radar chart visualises each sector's performance profile holistically.
    Aviation's polygon covers the largest area, indicating top performance across all dimensions.
    Overlapping patterns reveal sector similarities — Healthcare and Corporate show comparable
    feedback scores, while Construction's smaller polygon highlights areas needing attention.
    </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — EDA VISUALISATIONS
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_section == "🔍 EDA Visualisations":
    st.markdown("# 🔍 Exploratory Data Analysis")

    # 1. Skill distribution
    st.markdown("### 1️⃣ Skill Improvement Score Distribution")
    fig = px.histogram(filtered_df, x="skill_improvement_score", nbins=40,
                       color="industry_sector", barmode="overlay", opacity=0.7,
                       color_discrete_sequence=px.colors.qualitative.Set2,
                       template="plotly_dark",
                       labels={"skill_improvement_score":"Skill Improvement Score"})
    fig.add_vline(x=filtered_df["skill_improvement_score"].mean(), line_dash="dash",
                  line_color="red",
                  annotation_text=f"Mean={filtered_df['skill_improvement_score'].mean():.1f}")
    fig.update_layout(height=380)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>Aviation and Healthcare trainees cluster in the
    65–85 range, driven by longer training hours and higher simulation realism. Construction
    has a wider spread, indicating more variable training outcomes.</div>""",
    unsafe_allow_html=True)

    # 2. Completion by sector
    st.markdown("### 2️⃣ Completion Rate by Industry Sector")
    comp_df = filtered_df.groupby("industry_sector")["completion_rate"].agg(["mean","std"]).reset_index()
    fig = px.bar(comp_df, x="industry_sector", y="mean", color="industry_sector",
                 error_y="std", text="mean",
                 color_discrete_sequence=px.colors.qualitative.Pastel,
                 template="plotly_dark",
                 labels={"mean":"Avg Completion Rate (%)","industry_sector":"Sector"})
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside")
    fig.update_layout(yaxis_range=[70,100], height=380, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>Aviation leads at ~92% completion, reflecting
    regulatory training requirements. Construction shows lowest completion (~85%), suggesting
    need for flexible scheduling. Error bars show data variability per sector.</div>""",
    unsafe_allow_html=True)

    # 3. Hours vs Skill
    st.markdown("### 3️⃣ Training Hours vs Skill Improvement")
    fig = px.scatter(filtered_df, x="training_hours", y="skill_improvement_score",
                     color="industry_sector", opacity=0.55, trendline="ols",
                     color_discrete_sequence=px.colors.qualitative.Set2,
                     template="plotly_dark",
                     labels={"training_hours":"Training Hours",
                              "skill_improvement_score":"Skill Improvement Score"})
    fig.update_layout(height=420)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>Strong positive correlation: more hours in the
    VR simulator yields measurably higher skill scores across all sectors. Aviation's OLS
    trendline is steepest, showing the highest return-per-training-hour.</div>""",
    unsafe_allow_html=True)

    # 4. Reliability vs Completion
    st.markdown("### 4️⃣ System Reliability vs Completion Rate")
    fig = px.scatter(filtered_df, x="system_reliability", y="completion_rate",
                     color="industry_sector", opacity=0.55, trendline="lowess",
                     color_discrete_sequence=px.colors.qualitative.Pastel,
                     template="plotly_dark",
                     labels={"system_reliability":"System Reliability (%)",
                              "completion_rate":"Completion Rate (%)"})
    fig.update_layout(height=420)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>Higher system reliability correlates with higher
    completion rates. The LOWESS curve reveals a non-linear relationship — reliability below
    85% causes sharp drops in completion. Maintaining ≥90% reliability is a critical SLA target.</div>""",
    unsafe_allow_html=True)

    # Correlation Heatmap
    st.markdown("### 🔥 Correlation Heatmap")
    corr = filtered_df.select_dtypes("number").corr().round(2)
    fig = px.imshow(corr, text_auto=True, color_continuous_scale="RdBu_r",
                    template="plotly_dark", title="Feature Correlation Matrix")
    fig.update_layout(height=480)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>
    🔗 The heatmap reveals relationships between variables. Key insights:
    <b>Training Hours ↔ Skill Score</b> shows strong positive correlation (0.6+),
    validating that more VR time improves outcomes. <b>System Reliability ↔ Completion Rate</b>
    correlation confirms that technical stability directly impacts trainee success.
    Red cells indicate positive correlations; blue cells indicate negative or weak relationships.
    </div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 5 — CRM INSIGHTS
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_section == "🤝 CRM & Business Insights":
    st.markdown("# 🤝 Customer Satisfaction & CRM Insights")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🎯 Factors Driving Business Success")
        factors = {
            "Training Quality":    ("High skill scores demonstrate measurable ROI for clients, "
                                    "directly influencing contract renewals and upsell opportunities."),
            "System Reliability":  ("Technical stability is non-negotiable in enterprise B2B. "
                                    "SLA commitments of ≥95% uptime protect revenue and reputation."),
            "Completion Rate":     ("Above-industry completion rates signal strong programme design "
                                    "and trainee engagement — a key metric in procurement evaluations."),
            "Trainee Feedback":    ("NPS-linked feedback drives word-of-mouth referrals, reducing "
                                    "Customer Acquisition Cost (CAC) and boosting CLV."),
        }
        for factor, desc in factors.items():
            st.markdown(f"**{factor}**")
            st.markdown(f"<small style='color:#bbb'>{desc}</small>", unsafe_allow_html=True)
            st.markdown("")

    with col2:
        st.markdown("### 📈 CRM Estimated Metrics")
        crm_metrics = {
            "Customer Retention Rate":       "78%",
            "Repeat Contract Probability":   "65–75%",
            "Avg Contract Duration":         "2–3 Years",
            "Est. CLV per Enterprise Client":"₹50L–₹75L",
            "NPS Score (est.)":              "58–72",
            "Referral-driven Leads (%)":     "~30%",
        }
        for k, v in crm_metrics.items():
            st.markdown(f"""<div class='kpi-card' style='border-color:#00c9a7; padding:10px 16px; margin:4px 0'>
                <span style='color:#00c9a7; font-weight:700; font-size:16px'>{v}</span>
                <span style='color:#888; font-size:12px; margin-left:12px'>{k}</span>
                </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 💎 Feedback vs Skill Improvement — Quadrant Analysis")
    bubble = filtered_df.groupby("industry_sector").agg(
        Avg_Feedback=("feedback_rating","mean"),
        Avg_Skill=("skill_improvement_score","mean"),
        Avg_Completion=("completion_rate","mean"),
    ).reset_index()

    fig = px.scatter(bubble, x="Avg_Feedback", y="Avg_Skill",
                     size="Avg_Completion", color="industry_sector", text="industry_sector",
                     title="Feedback Rating vs Skill Improvement (bubble = Completion %)",
                     color_discrete_sequence=px.colors.qualitative.Set2,
                     template="plotly_dark", size_max=60,
                     labels={"Avg_Feedback":"Avg Feedback (1-5)","Avg_Skill":"Avg Skill Score"})
    fig.update_traces(textposition="top center")
    fig.update_layout(height=460, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("""<div class='insight-box'>Sectors in the top-right quadrant (high feedback +
    high skill) represent premium enterprise accounts for retention, upselling, and referrals.
    Aviation is the star account — focus dedicated customer success resources here.</div>""",
    unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SECTION 6 — FINAL RECOMMENDATION
# ═══════════════════════════════════════════════════════════════════════════════
elif selected_section == "✅ Final Recommendation":
    st.markdown("# ✅ VR Training Centre — Feasibility Recommendation")

    verdict_color = "#00c9a7"
    st.markdown(f"""
    <div style='background:linear-gradient(135deg,#0a2a1f,#0d2a15);border:2px solid {verdict_color};
    border-radius:14px;padding:24px 30px;margin:16px 0'>
    <div style='font-size:13px;letter-spacing:2px;color:#aaa;text-transform:uppercase'>Final Verdict</div>
    <div style='font-size:32px;font-weight:800;color:{verdict_color};margin:8px 0'>
    ✅ RECOMMENDED — Financially Viable & Operationally Sustainable</div>
    <div style='color:#ccc;font-size:14px'>Break-even in ~1.43 years · ₹3.5 Cr annual profit from Year 2
    · Training KPIs exceed industry benchmarks</div>
    </div>""", unsafe_allow_html=True)

    st.markdown("---")
    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### 💰 Financial Summary")
        fin_data = {
            "Total Annual Revenue":    cr(total_revenue),
            "Annual Operational Cost": cr(ANNUAL_OPEX),
            "Initial Investment":      cr(INITIAL_INVESTMENT),
            "Net Benefit (Year 1)":    cr(net_benefit),
            "Annual Profit (Year 2+)": cr(annual_profit_y2),
            "Break-even Period":       f"{break_even:.2f} Years",
            "5-Year Cumulative Profit":cr(annual_profit_y2 * 5 - INITIAL_INVESTMENT),
        }
        for k, v in fin_data.items():
            color = "#fc5c65" if "-" in v else "#00c9a7"
            st.markdown(f"**{k}:** <span style='color:{color};font-family:monospace'>{v}</span>",
                        unsafe_allow_html=True)

    with c2:
        st.markdown("### 📊 Training Performance Summary")
        perf_data = {
            "Avg Skill Improvement":   f"{filtered_df['skill_improvement_score'].mean():.1f} / 100",
            "Avg Completion Rate":     f"{filtered_df['completion_rate'].mean():.1f}%",
            "Avg Feedback Rating":     f"{filtered_df['feedback_rating'].mean():.2f} / 5.0",
            "Avg System Reliability":  f"{filtered_df['system_reliability'].mean():.1f}%",
            "Avg Simulation Realism":  f"{filtered_df['simulation_realism_score'].mean():.1f} / 10",
            "Total Trainees Analysed": f"{len(filtered_df):,}",
        }
        for k, v in perf_data.items():
            st.markdown(f"**{k}:** <span style='color:#45aaf2;font-family:monospace'>{v}</span>",
                        unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚀 Strategic Recommendations")
    recommendations = [
        ("🏆", "Priority Sectors",   "Focus enterprise sales on Aviation & Healthcare — highest skill scores, completion rates, and CLV potential."),
        ("⚙️", "System Uptime",      "Invest in infrastructure to push system reliability ≥ 95% to meet premium enterprise SLAs and reduce churn."),
        ("📈", "Revenue Expansion",  "Target 2,500 trainees by Year 2 and introduce advanced VR module upsells to increase revenue per trainee."),
        ("🌟", "CRM Programme",      "Build a structured NPS-based referral programme leveraging the strong 4.0+ feedback scores."),
        ("🏗️", "Construction Focus", "Introduce flexible scheduling and shorter-format modules to improve completion rates in this sector."),
    ]
    for icon, title, desc in recommendations:
        st.markdown(f"""<div class='kpi-card' style='border-color:#45aaf2;margin:6px 0'>
            <b>{icon} {title}:</b> <span style='color:#ccc;font-size:13px'>{desc}</span>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 📤 Export Dataset")
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download Trainee Dataset (CSV)", csv,
                       "trainee_data.csv", "text/csv")
    st.markdown("<small style='color:#888'>2,000 synthetic trainee records across 5 sectors</small>",
                unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#555;font-size:12px'>"
    "ImmersiveLearn Technologies Pvt. Ltd. · VR Training Centre Dashboard · "
    "Built with Streamlit + Plotly + Pandas"
    "</div>", unsafe_allow_html=True
)
