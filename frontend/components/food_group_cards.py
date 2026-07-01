import streamlit as st


def food_group_cards(food_groups):

    st.markdown("## 🥗 Clinical Food Groups")

    if not food_groups:

        st.info("No food groups identified.")

        return

    colors = [

        "#22c55e",

        "#3b82f6",

        "#f59e0b",

        "#8b5cf6",

        "#ef4444",

        "#14b8a6"

    ]

    cols = st.columns(2)

    for i, group in enumerate(food_groups):

        with cols[i % 2]:

            color = colors[i % len(colors)]

            name = (

                group.get("group")

                or group.get("group_name")

                or "Unknown"

            )

            description = group.get(

                "description",

                "No description available."

            )

            basis = group.get(

                "interaction_basis",

                "-"

            )

            st.markdown(

                f"""
<div style="
background:#111827;
padding:22px;
border-radius:18px;
margin-bottom:20px;
border-left:8px solid {color};
box-shadow:0px 6px 18px rgba(0,0,0,.25);
">

<h3 style="
color:white;
margin-bottom:15px;
">

🥗 {name}

</h3>

<p style="
color:#CBD5E1;
line-height:1.7;
">

{description}

</p>

<div style="
margin-top:18px;
padding:10px;
background:#1F2937;
border-radius:10px;
">

<b style="color:#22c55e;">

Interaction Basis

</b>

<br><br>

<span style="color:white;">

{basis}

</span>

</div>

</div>

""",

                unsafe_allow_html=True

            )