import streamlit as st


def sidebar() -> str:
    st.sidebar.title("📒 Contact Manager")
    return st.sidebar.radio(
        "Navigation",
        ["View Contacts", "Add Contact"]
    )
