import streamlit as st


def interaction_cards(interactions):

    st.markdown("## 💊 Drug Interactions")

    if not interactions:

        st.success("✅ No clinically significant interactions detected.")
        return

    severity_colors = {
        "High": "#ef4444",
        "Moderate": "#f59e0b",
        "Low": "#3b82f6",
        "None": "#10b981"
    }

    severity_icons = {
        "High": "🔴",
        "Moderate": "🟠",
        "Low": "🔵",
        "None": "🟢"
    }

    for interaction in interactions:

        severity = interaction.get(
            "severity",
            "None"
        )

        color = severity_colors.get(
            severity,
            "#10b981"
        )

        icon = severity_icons.get(
            severity,
            "🟢"
        )

        drug = interaction.get(
            "drug",
            "Unknown"
        )

        drug_class = interaction.get(
            "drug_class",
            "-"
        )

        mechanism = interaction.get(
            "mechanism",
            "-"
        )

        effect = (
            interaction.get("clinical_effect")
            or interaction.get("effect")
            or "-"
        )

        recommendation = interaction.get(
            "recommendation",
            "-"
        )

        explanation = interaction.get(
            "clinical_explanation",
            ""
        )

        st.markdown(

            f"""
<div style="
background:#111827;
padding:22px;
border-radius:18px;
border-left:8px solid {color};
margin-bottom:18px;
box-shadow:0px 6px 18px rgba(0,0,0,.25);
">

<h2 style="margin-bottom:15px;color:white;">
💊 {drug}
</h2>

<div style="
display:grid;
grid-template-columns:180px auto;
row-gap:10px;
column-gap:15px;
font-size:16px;
">

<div><b>Drug Class</b></div>
<div>{drug_class}</div>

<div><b>Severity</b></div>
<div style="color:{color};font-weight:bold;">
{icon} {severity}
</div>

<div><b>Mechanism</b></div>
<div>{mechanism}</div>

<div><b>Clinical Effect</b></div>
<div>{effect}</div>

<div><b>Recommendation</b></div>
<div>{recommendation}</div>

</div>

</div>

""",

            unsafe_allow_html=True

        )

        if explanation:

            with st.expander("📖 Clinical Explanation"):

                st.write(explanation)