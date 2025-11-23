import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

import streamlit as st

api_key = st.secrets["API_KEY"]  # works ONLY on Streamlit Cloud

st.title("My Streamlit Playbook")
st.write("API key loaded successfully!")
