import json
import streamlit as st
from datetime import datetime


def report_download(result):

    st.markdown("## 📄 Clinical Report")

    generated = result.get(
        "generated_at",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    food = result.get(
        "food",
        "-"
    )

    risk = result.get(
        "overall_risk",
        "-"
    )

    interactions = len(
        result.get(
            "interactions",
            []
        )
    )

    nutrients = len(
        result.get(
            "nutrients",
            []
        )
    )

    groups = len(
        result.get(
            "food_groups",
            []
        )
    )

    recommendations = result.get(
        "recommendations",
        []
    )

    with st.container(border=True):

        st.markdown(
            f"""
### 💊 RxEats AI Clinical Report

**Generated:** {generated}

**Food:** {food}

**Overall Risk:** {risk}

**Food Groups:** {groups}

**Nutrients:** {nutrients}

**Drug Interactions:** {interactions}
"""
        )

        if recommendations:

            st.markdown("### ✅ Recommendations")

            for recommendation in recommendations:

                st.markdown(
                    f"- {recommendation}"
                )

    c1, c2 = st.columns(2)

    with c1:

        st.download_button(

            label="⬇ Download JSON",

            data=json.dumps(
                result,
                indent=4
            ),

            file_name=f"{food}_clinical_report.json",

            mime="application/json",

            use_container_width=True

        )

    with c2:

        report = f"""
RxEats AI Clinical Report

Generated : {generated}

Food : {food}

Overall Risk : {risk}

Food Groups : {groups}

Drug Interactions : {interactions}

Nutrients : {nutrients}

Summary

{result.get("summary","")}

Recommendations

"""

        for recommendation in recommendations:

            report += f"\n• {recommendation}"

        st.download_button(

            label="⬇ Download TXT Report",

            data=report,

            file_name=f"{food}_clinical_report.txt",

            mime="text/plain",

            use_container_width=True

        )