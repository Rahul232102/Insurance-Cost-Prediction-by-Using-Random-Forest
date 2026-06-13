import streamlit as st
import pandas as pd
import joblib

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Insurance Cost Predictor",
    page_icon="💰",
    layout="centered"
)

# ─────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Serif+Display&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp{
    background: linear-gradient(135deg,#f0f9ff 0%,#e0f2fe 50%,#dbeafe 100%);
}

/* HERO */
.hero-banner{
    background: linear-gradient(135deg,#0f766e,#0891b2,#2563eb);
    border-radius:20px;
    padding:2.5rem;
    text-align:center;
    margin-bottom:2rem;
    box-shadow:0 8px 32px rgba(37,99,235,0.25);
}

.hero-banner h1{
    color:white;
    margin:0;
    font-family:'DM Serif Display',serif;
    font-size:2.4rem;
}

.hero-banner p{
    color:rgba(255,255,255,0.85);
}

.hero-icon{
    font-size:4rem;
    display:block;
    margin-bottom:10px;
}

/* SECTION TITLE */
.section-header{
    font-size:0.8rem;
    font-weight:700;
    letter-spacing:0.1em;
    text-transform:uppercase;
    color:#2563eb;
    margin-top:1.5rem;
    margin-bottom:0.8rem;
}

/* INFO CARD */
.info-strip{
    background:white;
    border-left:5px solid #2563eb;
    border-radius:12px;
    padding:1rem;
    margin-bottom:1.5rem;
}

/* BUTTON */
div[data-testid="stButton"] > button{
    width:100%;
    background:linear-gradient(135deg,#2563eb,#1d4ed8)!important;
    color:white!important;
    border:none!important;
    border-radius:12px!important;
    font-size:1rem!important;
    font-weight:600!important;
    padding:0.8rem!important;
}

/* RESULT CARD */
.result-card{
    background:linear-gradient(135deg,#dcfce7,#bbf7d0);
    border:2px solid #22c55e;
    border-radius:18px;
    padding:2rem;
    text-align:center;
    margin-top:1.5rem;
}

.result-icon{
    font-size:4rem;
}

.result-value{
    font-size:2rem;
    font-weight:700;
    color:#166534;
}

.result-text{
    color:#14532d;
}

.footer{
    text-align:center;
    margin-top:2rem;
    color:gray;
    font-size:0.8rem;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# LOAD MODEL FILES
# ─────────────────────────────────────────────────────────────
@st.cache_resource
def load_artifacts():
    model = joblib.load("insurance_model.pkl")
    scaler = joblib.load("scaler.pkl")
    columns = joblib.load("columns.pkl")
    return model, scaler, columns

model, scaler, expected_columns = load_artifacts()

# ─────────────────────────────────────────────────────────────
# HERO SECTION
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <span class="hero-icon">💰</span>
    <h1>Insurance Cost Predictor</h1>
    <p>AI-powered Health Insurance Premium Estimator</p>
    <p>Built by Rahul Maurya</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# INFO CARD
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="info-strip">
Estimate your annual insurance charges using machine learning.
Fill in the details below and click Predict.
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────
# PERSONAL DETAILS
# ─────────────────────────────────────────────────────────────
st.markdown(
    '<div class="section-header">👤 Personal Information</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    age = st.slider(
        "🎂 Age",
        18,
        100,
        30
    )

with col2:
    gender = st.selectbox(
        "⚧ Gender",
        ["Male", "Female"]
    )

# ─────────────────────────────────────────────────────────────
# HEALTH DETAILS
# ─────────────────────────────────────────────────────────────
st.markdown(
    '<div class="section-header">🩺 Health Information</div>',
    unsafe_allow_html=True
)

col3, col4 = st.columns(2)

with col3:
    bmi = st.number_input(
        "⚖️ BMI",
        min_value=10.0,
        max_value=60.0,
        value=25.0,
        step=0.1
    )

with col4:
    children = st.number_input(
        "👶 Number of Children",
        min_value=0,
        max_value=10,
        value=0
    )

col5, col6 = st.columns(2)

with col5:
    smoker = st.selectbox(
        "🚬 Smoker",
        ["No", "Yes"]
    )

with col6:
    region = st.selectbox(
        "🌎 Region",
        ["Choose Region","southwest", "southeast", "northwest", "northeast"]
    )

# ─────────────────────────────────────────────────────────────
# LIVE SUMMARY
# ─────────────────────────────────────────────────────────────
st.markdown("---")

st.write("### 📋 Summary")

st.info(
    f"""
    Age: {age}
    
    Gender: {gender}
    
    BMI: {bmi}
    
    Children: {children}
    
    Smoker: {smoker}
    
    Region: {region}
    """
)

# ─────────────────────────────────────────────────────────────
# PREDICT BUTTON
# ─────────────────────────────────────────────────────────────
predict = st.button(
    "🔍 Predict Insurance Cost",
    use_container_width=True
)

if predict:
    if region == "Choose Region":
        st.warning("⚠️ Please select a region.")
        st.stop()

    is_female = 1 if gender == "Female" else 0
    is_smoker = 1 if smoker == "Yes" else 0
    bmi_category_obese = 1 if bmi >= 30 else 0

    input_data = pd.DataFrame({
        "age": [age],
        "is_female": [is_female],
        "bmi": [bmi],
        "children": [children],
        "is_smoker": [is_smoker],

        "region_northeast": [1 if region == "northeast" else 0],
        "region_northwest": [1 if region == "northwest" else 0],
        "region_southeast": [1 if region == "southeast" else 0],
        "region_southwest": [1 if region == "southwest" else 0],

        "bmi_category_obese": [bmi_category_obese]
    })

    # Ensure column order
    for col in expected_columns:
        if col not in input_data.columns:
            input_data[col] = 0

    input_data = input_data[expected_columns]

    scaled_input = scaler.transform(input_data)

    prediction = model.predict(scaled_input)[0]

    st.markdown(f"""
    <div class="result-card">
        <div class="result-icon">💰</div>
        <div class="result-value">₹ {prediction:,.2f}</div>
        <div class="result-text">
            Estimated Insurance Charges
        </div>
    </div>
    """, unsafe_allow_html=True)

    if is_smoker == 1:
        st.warning(
            "🚬 Smoking significantly increases insurance premiums."
        )

    if bmi >= 30:
        st.warning(
            "⚠️ Obesity may contribute to higher insurance costs."
        )

    st.success(
        "Prediction generated successfully."
    )

# ─────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
Insurance Cost Predictor • Machine Learning Project 
</div>
""", unsafe_allow_html=True)