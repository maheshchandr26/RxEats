import streamlit as st


def header():

    st.markdown(
        """
        <style>

        .hero{

            background:linear-gradient(
            90deg,
            #2563eb,
            #0f172a);

            padding:35px;

            border-radius:20px;

            color:white;

            margin-bottom:25px;

            box-shadow:0 12px 30px rgba(0,0,0,.35);

        }

        .hero h1{

            font-size:46px;

            margin-bottom:8px;

        }

        .hero p{

            font-size:20px;

            color:#d1d5db;

        }

        </style>

        <div class="hero">

        <h1>💊 RxEats AI</h1>

        <p>
        Knowledge Graph Powered Clinical
        Food–Drug Interaction Assistant
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )