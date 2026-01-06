import streamlit as st
from services.contact_service import ContactService


def view_contacts_page():
    st.header("📒 Contacts")

    search = st.text_input("Search contacts")

    contacts = ContactService.search_contacts(search)

    if not contacts:
        st.info("No contacts found.")
        return

    for contact in contacts:
        col1, col2 = st.columns([4, 1])
        with col1:
            st.write(
                f"**{contact.name}**  \n"
                f"📞 {contact.phone}  \n"
                f"✉️ {contact.email}"
            )
        with col2:
            if st.button("🗑️", key=contact.id):
                ContactService.delete_contact(contact.id)
                st.rerun()
        st.divider()
