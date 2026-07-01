import streamlit as st

from components.sidebar import sidebar
from components.header import header
from components.dashboard import dashboard

from utils.api import analyze

st.set_page_config(
    page_title="RxEats AI",
    page_icon="💊",
    layout="wide"
)

patient = sidebar()

header()

if patient["analyze"]:

    result = analyze(
        patient["food"],
        patient["medications"]
    )

    dashboard(result)