import streamlit as st

# App title and description
st.title("🎓 Student Dropout Prediction System")
st.write("Enter the student details below to predict the dropout status.")

st.markdown("---")

# User Interface Form (Input sliders)
attendance = st.slider("Attendance Percentage (%)", min_value=0, max_value=100, value=85)
assignment = st.slider("Assignment Score (Out of 100)", min_value=0, max_value=100, value=75)
study_hours = st.slider("Study Hours Per Week", min_value=0, max_value=50, value=15)

# Prediction Logic Trigger
if st.button("Predict Status"):
    st.markdown("### Result:")
    
    # Sensible criteria: If attendance is less than 65% OR assignment score is less than 55
    if attendance < 65 or assignment < 55:
        st.error("⚠️ Warning: The student is at risk of dropping out!")
    else:
        st.success("✅ Good News: The student is safe and likely to continue!")