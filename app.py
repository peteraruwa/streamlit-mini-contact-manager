import streamlit as st
from ui.sidebar import sidebar
from ui.add_contact import add_contact_page
from ui.view_contacts import view_contacts_page


st.set_page_config(page_title="Mini Contact Manager", layout="centered")

page = sidebar()

if page == "Add Contact":
    add_contact_page()
else:
    view_contacts_page()
