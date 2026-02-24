import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import math
from datetime import datetime

# =========================================================
# BUSINESS INTELLIGENCE AI AGENT - SaaS Ready MVP
# =========================================================

# ---------------------------------------------------------
# 1️⃣ INPUT COLLECTION
# ---------------------------------------------------------

def collect_inputs():
    st.header("1️⃣ Business Identity")

    sector = st.text_input("Main sector")
    niche = st.text_input("Sub-sector / niche")
    customer_type = st.selectbox("Customer type", ["B2B", "B2C", "Mixed"])
    current_geo = st.text_input("Current operating geography")
    target_geo = st.text_input("Target expansion geography")

    st.header("2️⃣ Strategic Capabilities")

    competencies = st.text_area("Key competencies")
    strengths = st.text_area("Unique strengths / differentiation")
    core_activities = st.text_area("Core activities")
    sales_channels = st.text_area("Current sales channels")

    st.header("3️⃣ Operational Context")

    constraints = st.text_area("Operational constraints")
    resources = st.text_area("Available resources (team, tools, facilities)")
    digital_maturity = st.slider("Digital maturity", 1, 10, 5)

    st.header("4️⃣ Strategic Objectives")

    objectives = st.text_area("Main business objectives (2–3)")
    growth_direction = st.selectbox("Growth direction", 
                                     ["Local Expansion", 
                                      "Regional Expansion", 
                                      "National Expansion", 
                                      "Export"])

    return {
        "sector": sector,
        "niche": niche,
        "customer_type": customer_type,
        "current_geo": current_geo,
        "target_geo": target_geo,
        "competencies": competencies,
        "strengths": strengths,
        "core_activities": core_activities,
        "sales_channels": sales_channels,
        "constraints": constraints,
        "resources": resources,
        "digital_maturity": digital_maturity,
        "objectives": objectives,
        "growth_direction": growth_direction
    }

# ---------------------------------------------------------
# 2️⃣ SCORING ENGINE
# ---------------------------------------------------------

def compute_readiness_score(data):
    score = 0

    if len(data["competencies"]) > 20:
        score += 20
    if len(data["strengths"]) > 20:
        score += 20
    if len(data["sales_channels"]) > 10:
        score += 15
    if data["digital_maturity"] > 6:
        score += 20
    if data["growth_direction"] in ["Regional Expansion", "National Expansion", "Export"]:
        score += 15
    if len(data["resources"]) > 15:
        score += 10

    return min(score, 100)

# ---------------------------------------------------------
# 3️⃣ MARKET MATCHING ENGINE
# ---------------------------------------------------------

def generate_market_recommendations(data):
    markets = []

    if "manufact" in data["sector"].lower():
        markets.append("Industrial supply chains")
        markets.append("Construction sector partnerships")

    if data["customer_type"] == "B2B":
        markets.append("Corporate procurement contracts")

    if data["digital_maturity"] > 6:
        markets.append("E-commerce and digital marketplaces")

    if data["growth_direction"] == "Export":
        markets.append("Regional export markets")

    if not markets:
        markets.append("Local niche market expansion")

    return markets

# ---------------------------------------------------------
# 4️⃣ RISK ENGINE
# ---------------------------------------------------------

def risk_analysis(data):
    risks = []

    if "logistic" in data["constraints"].lower():
        risks.append(("Logistics Risk", "Diversify transport and suppliers"))

    if data["digital_maturity"] < 4:
        risks.append(("Low Digital Presence", "Invest in basic digital marketing"))

    if len(data["resources"]) < 15:
        risks.append(("Limited Resources", "Start with micro-pilot strategy"))

    if not risks:
        risks.append(("Operational Stability", "Maintain current optimization efforts"))

    return risks

# ---------------------------------------------------------
# 5️⃣ ACTION PLAN ENGINE (60 DAYS)
# ---------------------------------------------------------

def generate_action_plan(data):
    plan = {
        "Week 1–2": [
            "Market validation interviews",
            "Competitor mapping in target area",
            "Refine value proposition"
        ],
        "Week 3–4": [
            "Launch pilot offer",
            "Activate existing sales channels",
            "Initiate first partnerships"
        ],
        "Week 5–6": [
            "Analyze customer feedback",
            "Optimize pricing strategy",
            "Strengthen supply reliability"
        ],
        "Week 7–8": [
            "Scale most successful channel",
            "Formalize long-term partnerships",
            "Prepare next expansion phase"
        ]
    }

    return plan

# ---------------------------------------------------------
# 6️⃣ STRATEGIC POSITIONING
# ---------------------------------------------------------

def generate_positioning(data):
    return f"""
This company positions itself in the {data['sector']} sector,
leveraging its strengths in {data['competencies']} to serve
{data['customer_type']} markets with a differentiated approach
focused on {data['strengths']}.
"""

# ---------------------------------------------------------
# 7️⃣ VISUALIZATION
# ---------------------------------------------------------

def create_radar_chart(score):
    labels = ["Readiness", "Digital", "Expansion", "Capabilities", "Resources"]
    values = [
        score,
        score * 0.8,
        score * 0.9,
        score * 0.85,
        score * 0.75
    ]

    angles = [n / float(len(labels)) * 2 * math.pi for n in range(len(labels))]
    values += values[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6,6), subplot_kw=dict(polar=True))
    ax.plot(angles, values)
    ax.fill(angles, values, alpha=0.25)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)

    return fig

# ---------------------------------------------------------
# 8️⃣ EXPORT REPORT
# ---------------------------------------------------------

def export_report(summary_text):
    st.download_button(
        label="Download Strategic Report",
        data=summary_text,
        file_name=f"AI_Strategic_Report_{datetime.now().date()}.txt",
        mime="text/plain"
    )

# ---------------------------------------------------------
# MAIN APPLICATION
# ---------------------------------------------------------

def main():
    st.title("🚀 DevEco-AI Strategic Market Intelligence Agent")
    st.info("No sensitive data is collected or stored.")

    data = collect_inputs()

    if st.button("Generate Strategic Analysis"):

        score = compute_readiness_score(data)
        markets = generate_market_recommendations(data)
        risks = risk_analysis(data)
        plan = generate_action_plan(data)
        positioning = generate_positioning(data)

        st.header("📊 Readiness Score")
        st.metric("Strategic Readiness", f"{score}/100")

        fig = create_radar_chart(score)
        st.pyplot(fig)

        st.header("🌍 Recommended Markets")
        for m in markets:
            st.write("- ", m)

        st.header("📅 60-Day Action Plan")
        for phase, actions in plan.items():
            st.subheader(phase)
            for act in actions:
                st.write("• ", act)

        st.header("⚠ Risk Analysis")
        for r, mitigation in risks:
            st.write(f"**{r}** → {mitigation}")

        st.header("🎯 Strategic Positioning")
        st.write(positioning)

        report_text = f"""
STRATEGIC REPORT

Score: {score}/100

Markets:
{markets}

Positioning:
{positioning}
"""

        export_report(report_text)


if __name__ == "__main__":
    main()
