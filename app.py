import streamlit as st
import pandas as pd
import pickle

# 1. Load the exported pipeline
@st.cache_resource # Keeps the model loaded in memory for fast performance
def load_model():
    with open('salary_pipeline.pkl', 'rb') as file:
        return pickle.load(file)

model = load_model()

# 2. Build the Web UI Header
st.title("💼 Salary Estimator")
st.write("Enter your professional details below to estimate your average salary.")

# 3. Create the input fields matching your exact column names
col1, col2 = st.columns(2)

with col1:
    rating = st.slider("Company Rating", 1.0, 5.0, 3.5, step=0.1)
    size = st.selectbox("Company Size", ['1 to 50 employees', '51 to 200 employees', '201 to 500 employees', '501 to 1000 employees', '1001 to 5000 employees', '5001 to 10000 employees', '10000+ employees'])
    ownership = st.selectbox("Type of Ownership", ['Company - Private', 'Company - Public', 'Government', 'Nonprofit Organization'])
    industry = st.text_input("Industry", "IT Services")
    sector = st.text_input("Sector", "Information Technology")
    revenue = st.selectbox("Company Revenue", ['Less than $1 million', '$1 to $5 million', '$5 to $10 million', '$10 to $25 million', '$25 to $50 million', '$50 to $100 million', '$100 to $500 million', '$500 million to $1 billion', '$1 to $2 billion', '$2 to $5 billion', '$5 to $10 billion', '$10+ billion'])
    company = st.text_input("Company Name", "Apple")
    state = st.text_input("Job State (2-letter code)", "NY")
    age = st.number_input("Age of Company (years)", min_value=0, max_value=200, value=15)

with col2:
    job_simp = st.selectbox("Job Simplified Title", ['data scientist', 'data engineer', 'analyst', 'machine learning engineer', 'manager', 'director'])
    seniority = st.selectbox("Seniority Level", ['na', 'jr', 'sr', 'lead', 'principal'])
    desc_len = st.number_input("Job Description Length (characters)", min_value=10, max_value=10000, value=500)
    
    st.write("**Skills Required:**")
    python = 1 if st.checkbox("Python") else 0
    excel = 1 if st.checkbox("Excel") else 0
    spark = 1 if st.checkbox("Spark") else 0
    aws = 1 if st.checkbox("AWS") else 0


# 4. Trigger Predictions
if st.button("Predict Expected Salary", type="primary"):
    # Structure inputs EXACTLY like the original training DataFrame columns
    input_data = pd.DataFrame([{
        'Rating': rating, 'Size': size, 'Type of ownership': ownership, 
        'Industry': industry, 'Sector': sector, 'Revenue': revenue, 
        'company_txt': company, 'job_state': state, 'age': age, 
        'python_yn': python,  'excel': excel, 'spark': spark,
        'aws': aws, 'job_simp': job_simp, 'seniority': seniority,
        'desc_len': desc_len
    }])
    
    # Preprocessing and inference execute implicitly through the pipeline
    prediction = model.predict(input_data)[0]
    
    st.success(f"### Estimated Average Salary: ${prediction:,.2f}K")
