import streamlit as st
st.title("Welcome to BMI Calculator")

weight = st.number_input("Enter your weight(in kgs)")

status=st.radio("Select your height format: ",('cms','m','feet'))

if(status=="cms"):
    height=st.number_input('Centimeters')
    try:
        bmi=weight/((height/100)**2)
    except:
        st.text("Enter correctly")
        
elif(status=="m"):
    height=st.number_input('meters')
    try:
        bmi=weight/(height**2)
    except:
        st.text("Enter correctly")
    
elif(status=="feet"):
    height=st.number_input('feet')
    try:
        bmi=weight/((height/3.28)**2)
    except:
        st.text("Enter correctly")
        
if(st.button("Calculate BMI:")):
    st.text("Your BMI index is {}".format(bmi))
    if bmi<16:
        st.error("You are extremely underweight")
    elif bmi>=16 and bmi<18.5:
        st.warning("You are underweight")
    elif bmi>=18.5 and bmi<25:
        st.success("Healthy")
    elif bmi>=25 and bmi<30:
        st.warning("Overweight")
    elif bmi>=30:
        st.error("Extremely overweight")
        