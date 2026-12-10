
import streamlit as st

st.title("The Insult Machine 💀")

st.write("Write something and I'll cuss it.")

smthing = st.text_input("Enter something:")

if st.button("Cuss it"):
    if smthing.strip():
        st.write(f"FUCK YOU: {smthing}")
    else:
        st.warning("You need to write something first!")
