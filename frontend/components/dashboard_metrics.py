import streamlit as st

def show_metrics(result):

    nutrients = len(result.get("nutrients", []))
    groups = len(result.get("food_groups", []))
    interactions = len(result.get("interactions", []))

    c1,c2,c3,c4 = st.columns(4)

    with c1:
        st.metric("🍽 Food", result["food"])

    with c2:
        st.metric("🧬 Nutrients", nutrients)

    with c3:
        st.metric("💊 Interactions", interactions)

    with c4:
        st.metric("🥗 Food Groups", groups)