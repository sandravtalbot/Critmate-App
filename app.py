import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="CRITMATE", page_icon="📐")
st.title("📐 CRITMATE")
st.write("Welcome! I'll help you turn your messy notes into a plan.")

# Sidebar for the secret key
with st.sidebar:
    my_key = st.text_input("Paste your OpenAI API Key here", type="password")

# Input boxes
p_type = st.text_input("What are you designing? (ex: Library, Chair)")
stage = st.selectbox("What stage are you at?", ["Concept", "Interim", "Final"])
notes = st.text_area("Paste your messy notes here...")

if st.button("Fix my notes!"):
    if not my_key:
        st.error("I need an API key to think!")
    else:
        client = OpenAI(api_key=my_key)
        # Telling the AI how to act
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": f"The student is doing a {p_type} at {stage} stage. Clean up these notes: {notes}"}]
        )
        st.success("Done! Here is your plan:")
        st.write(response.choices[0].message.content)