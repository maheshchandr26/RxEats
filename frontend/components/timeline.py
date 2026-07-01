import streamlit as st

def show_reasoning(path):

    st.markdown("## 🧠 AI Reasoning Path")

    if not path:

        st.info("No reasoning available.")

        return

    for route in path:

        chain=[]

        for node in route:

            chain.append(node["node"])

        st.markdown(" ➜ ".join(chain))