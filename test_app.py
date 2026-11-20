import streamlit as st

st.set_page_config(page_title="CampusBot Test")

st.title("🎓 Welcome to CampusBot!")

st.subheader("Your Campus. Your Answers. Anytime.")

st.success("Streamlit is working successfully!")

st.write("This is your first CampusBot test page.")

name = st.text_input("Enter your name")

if st.button("Submit"):
    st.write(f"Hello, {name}! Welcome to CampusBot.")