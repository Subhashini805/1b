import streamlit as st
import pandas as pd
st.sidebar.title("My Profile")
st.sidebar.write("Name: Subha")
st.sidebar.write("Course: Python + Streamlit")
st.sidebar.write("College: Ammu college")
st.sidebar.success("Learning Web Development")
st.title("Student Marks Web App")
st.write("Enter your marks and check your result")

name = st.text_input("Enter your name")

maths = st.number_input("Maths Marks", min_value=0, max_value=100, value=0)
python = st.number_input("Python Marks", min_value=0, max_value=100, value=0)
english = st.number_input("English Marks", min_value=0, max_value=100, value=0)

if st.button("Check Result"):
    total = maths + python + english
    percentage = total / 3

    st.success(f"Hello {name}")
    st.write("Total Marks:", total, "/ 300")
    st.write("Percentage:", round(percentage, 2), "%")

    if percentage >= 90:
        st.balloons()
        st.write("Grade: A+ Excellent")
    elif percentage >= 75:
        st.write("Grade: A Very Good")
    elif percentage >= 50:
        st.write("Grade: B Pass")
    else:
        st.error("Grade: Fail, Try Again")

    st.subheader("Your Marks Chart")
    data = pd.DataFrame(
        {"Marks": [maths, python, english]},
        index=["Maths", "Python", "English"]
    )
    st.bar_chart(data,color="#9C27B0")