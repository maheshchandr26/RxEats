import streamlit as st


def sidebar():

    st.sidebar.title("💊 RxEats AI")

    st.sidebar.markdown("---")

    name = st.sidebar.text_input(
        "Patient Name"
    )

    age = st.sidebar.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25
    )

    gender = st.sidebar.selectbox(
        "Gender",
        [
            "Male",
            "Female",
            "Other"
        ]
    )

    st.sidebar.markdown("---")

    medications = st.sidebar.text_area(
        "Current Medications",
        placeholder="Example:\nOmeprazole\nWarfarin\nMetformin"
    )

    st.sidebar.markdown("---")

    food = st.sidebar.text_input(
        "Food",
        placeholder="Example: Pizza"
    )

    analyze = st.sidebar.button(
        "🔍 Analyze",
        use_container_width=True
    )

    meds = [
        x.strip()
        for x in medications.splitlines()
        if x.strip()
    ]

    return {

        "name": name,

        "age": age,

        "gender": gender,

        "food": food,

        "medications": meds,

        "analyze": analyze

    }