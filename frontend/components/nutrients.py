import streamlit as st

def show_nutrients(nutrients):

    st.markdown("## 🧬 Nutritional Profile")

    if not nutrients:

        st.info("No nutrients available.")

        return

    cols = st.columns(4)

    for i,n in enumerate(nutrients):

        with cols[i%4]:

            st.markdown(f"""
            <div style="
            background:#111827;
            padding:18px;
            border-radius:18px;
            text-align:center;
            margin-bottom:15px;
            ">

            <h3>{n["name"]}</h3>

            <h2 style="color:#22c55e;">
            {n["value"]}
            </h2>

            </div>
            """,
            unsafe_allow_html=True)