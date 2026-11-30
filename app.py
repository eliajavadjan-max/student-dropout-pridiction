import streamlit as st
import pandas as pd
import plotly.express as px

from database import create_table, signup_user, login_user
from prediction import predict_dropout

st.set_page_config(
    page_title="Student Dropout Prediction",
    page_icon="🎓",
    layout="wide"
)

create_table()

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# LOGIN AND SIGNUP
if not st.session_state.logged_in:

    st.title("🎓 Student Dropout Prediction")
    st.write("Student Risk Analysis System")

    choice = st.radio("Select Option", ["Login", "Signup"])

    if choice == "Login":

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if username and password:

                if login_user(username, password):
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.rerun()

                else:
                    st.error("Invalid username or password")

            else:
                st.warning("Enter both username and password")

    else:

        username = st.text_input("Create Username")
        password = st.text_input("Create Password", type="password")
        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Signup"):

            if not username or not password or not confirm_password:
                st.warning("Please fill all fields")

            elif len(password) < 6:
                st.warning("Password must be at least 6 characters")

            elif password != confirm_password:
                st.error("Passwords do not match")

            else:

                if signup_user(username, password):
                    st.success("Account created successfully! Please Login.")

                else:
                    st.error("Username already exists")


# MAIN DASHBOARD
else:

    st.sidebar.title("Student Dropout System")

    page = st.sidebar.radio(
        "Navigation",
        ["Dashboard", "Prediction"]
    )

    st.sidebar.write(f"Logged in: {st.session_state.username}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()


    # DASHBOARD PAGE
    if page == "Dashboard":

        st.title("Student Dropout Prediction Dashboard")

        st.write("Welcome to the Student Risk Analysis Dashboard")

        data = pd.DataFrame({
            "Category": ["Low Risk", "Medium Risk", "High Risk"],
            "Students": [65, 25, 10]
        })

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Students", "100")
        col2.metric("At Risk Students", "35")
        col3.metric("Dropout Rate", "10%")

        st.subheader("Student Risk Distribution")

        fig = px.pie(
            data,
            names="Category",
            values="Students",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Sample Student Data")

        sample_data = pd.DataFrame({
            "Student": ["Student 1", "Student 2", "Student 3",
                        "Student 4", "Student 5"],
            "Attendance": [90, 45, 70, 30, 85],
            "Marks": [85, 30, 60, 25, 90],
            "Risk": ["Low", "High", "Medium", "High", "Low"]
        })

        st.dataframe(sample_data, use_container_width=True)


    # PREDICTION PAGE
    elif page == "Prediction":

        st.title("Student Dropout Risk Prediction")

        st.write("Enter student information below")

        attendance = st.slider(
            "Attendance Percentage",
            0, 100, 75
        )

        marks = st.slider(
            "Average Marks",
            0, 100, 60
        )

        study_hours = st.slider(
            "Daily Study Hours",
            0, 12, 3
        )

        fee_status = st.selectbox(
            "Fee Status",
            ["Paid", "Unpaid"]
        )

        if st.button("Predict Risk"):

            result = predict_dropout(
                attendance,
                marks,
                study_hours,
                fee_status
            )

            st.subheader("Prediction Result")

            if result == "High Risk":
                st.error("High Dropout Risk")

            elif result == "Medium Risk":
                st.warning("Medium Dropout Risk")

            else:
                st.success("Low Dropout Risk")

            st.write("Risk Category:", result)