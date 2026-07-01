import streamlit as st


def metrics(result):

    c1,c2,c3,c4,c5 = st.columns(5)

    c1.metric(
        "🍕 Food",
        result["food"]
    )

    c2.metric(
        "⚠ Risk",
        result["overall_risk"]
    )

    c3.metric(
        "💊 Drugs",
        len(result["interactions"])
    )

    c4.metric(
        "🧬 Nutrients",
        len(result["nutrients"])
    )

    c5.metric(
        "🥗 Groups",
        len(result["food_groups"])
    )