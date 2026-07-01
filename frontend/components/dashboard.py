import streamlit as st
import json

from components.metrics import metrics
from components.interaction_cards import interaction_cards
from components.food_group_cards import food_group_cards
from components.nutrient_cards import nutrient_cards
from components.report_download import report_download
try:
    from components.knowledge_graph import show_graph
except:
    show_graph = None


def dashboard(result):

    st.markdown("## 📊 Clinical Dashboard")

    metrics(result)

    st.divider()

    risk_col, summary_col = st.columns([1, 2])

    with risk_col:

        risk = result["overall_risk"]

        colors = {
            "High": "#ef4444",
            "Moderate": "#f59e0b",
            "Low": "#3b82f6",
            "None": "#10b981"
        }

        icons = {
            "High": "🔴",
            "Moderate": "🟠",
            "Low": "🔵",
            "None": "🟢"
        }

        color = colors.get(risk, "#10b981")
        icon = icons.get(risk, "🟢")

        st.markdown(
            f"""
            <div style="
                background:#111827;
                border-radius:18px;
                padding:35px;
                text-align:center;
                border-left:10px solid {color};
                box-shadow:0px 5px 25px rgba(0,0,0,.25);
            ">

            <h1 style="
                font-size:55px;
                margin-bottom:10px;
                color:{color};
            ">
            {icon}
            </h1>

            <h2 style="color:white;">
            {risk}
            </h2>

            <p style="
                color:#cbd5e1;
                font-size:18px;
            ">
            Clinical Risk Assessment
            </p>

            </div>
            """,
            unsafe_allow_html=True,
        )

    with summary_col:

        st.markdown("### 📋 Clinical Summary")

        st.markdown(
            f"""
            <div style="
                background:#1f2937;
                padding:25px;
                border-radius:18px;
                color:white;
                min-height:220px;
                font-size:18px;
                line-height:1.8;
            ">
            {result['summary']}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    left, right = st.columns([1, 2])

    with left:

        food_group_cards(
        result["food_groups"]
)


    with right:

        interaction_cards(
    result["interactions"]
)


    st.divider()


    interactions = result["interactions"]



    st.divider()

    st.markdown("## 🧠 AI Reasoning")

    reasoning = result.get(
        "reasoning_path",
        []
    )

    if reasoning:

        for path in reasoning:

            chain = []

            for node in path:

                value = node.get("node")

                if value:

                    chain.append(value)

            if chain:

                st.info(" ➜ ".join(chain))

    else:

        st.info("No reasoning available.")

    st.divider()

    st.markdown("## 🔗 Knowledge Graph")

    with st.expander("View Knowledge Graph"):

     st.json(result["knowledge_graph"])

    st.divider()


    report_download(result)