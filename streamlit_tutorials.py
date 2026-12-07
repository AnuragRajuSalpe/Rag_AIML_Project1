# streamlit_tutorials.py
import streamlit as st

st.text("Lets get started")

# Conditional logic with widgets

# 1. Button
name = st.text_input("Enter your name:")
if st.button("Greet"):
    if name.strip():
        st.success(f"Hello, {name}!")
    else:
        st.warning("Please enter your name first.")



# 3. Radio buttons
level = st.radio("Your Python level:", ["Beginner", "Intermediate", "Advanced"])
if level == "Beginner":
    st.write("Start with the basics: variables, loops, and functions.")
elif level == "Intermediate":
    st.write("Try building small projects and using libraries.")
else:
    st.write("Explore async, decorators, and performance tuning.")

# 4. Selectbox
language = st.selectbox("Favorite language:", ["Python", "C++", "Java", "JavaScript"])
st.write(f"You selected: {language}")

# 5. Slider
age = st.slider("Your age:", 0, 100, 25)
if age < 18:
    st.error("You are under 18.")
else:
    st.success("You are 18 or older.")
