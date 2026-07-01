import streamlit as st
import pandas as pd
import plotly.express as px


def nutrient_cards(nutrients):

    st.markdown("## 🧬 Nutritional Profile")

    if not nutrients:

        st.info("No nutrient information available.")

        return

    cols = st.columns(4)

    for i, nutrient in enumerate(nutrients):

        with cols[i % 4]:

            name = nutrient.get("name", "")

            value = nutrient.get("value", 0)

            st.markdown(
                f"""
                <div style="
                    background:#111827;
                    border-radius:18px;
                    padding:18px;
                    text-align:center;
                    margin-bottom:15px;
                    box-shadow:0px 6px 16px rgba(0,0,0,.25);
                ">

                <h4 style="
                    color:white;
                    margin-bottom:12px;
                ">
                {name}
                </h4>

                <h2 style="
                    color:#22c55e;
                    margin:0;
                ">
                {value}
                </h2>

                </div>
                """,
                unsafe_allow_html=True
            )

    df = pd.DataFrame(nutrients)

    fig = px.bar(

        df,

        x="name",

        y="value",

        color="value",

        color_continuous_scale="Viridis",

        title="Nutrient Distribution"

    )

    fig.update_layout(

        template="plotly_dark",

        height=450,

        showlegend=False,

        margin=dict(

            l=20,

            r=20,

            t=50,

            b=20

        )

    )

    fig.update_traces(

        text=df["value"],

        textposition="outside"

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )

    fig2 = px.pie(

        df,

        names="name",

        values="value",

        hole=.45,

        title="Nutrient Composition"

    )

    fig2.update_layout(

        template="plotly_dark",

        height=500

    )

    st.plotly_chart(

        fig2,

        use_container_width=True

    )