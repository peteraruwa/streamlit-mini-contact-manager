import streamlit as st
from services.contact_service import ContactService


def add_contact_page():
    st.header("➕ Add Contact")

    # Initialize success flag
    if "contact_saved" not in st.session_state:
        st.session_state.contact_saved = False

    with st.form("add_contact_form"):
        name = st.text_input("Name")
        phone = st.text_input("Phone")
        email = st.text_input("Email (optional)")

        submitted = st.form_submit_button("Save Contact")

        if submitted:
            try:
                ContactService.add_contact(name, phone, email)
                st.session_state.contact_saved = True
                st.rerun()
            except ValueError as e:
                st.error(str(e))

    # ✅ Success message AFTER rerun
    if st.session_state.contact_saved:
        st.success("Contact saved successfully.")
        st.session_state.contact_saved = False
    st.session_state.clear()
