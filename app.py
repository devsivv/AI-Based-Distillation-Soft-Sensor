import streamlit as st
import pandas as pd
import joblib

# ==================================================
# LOAD TRAINED MODEL
# ==================================================

model = joblib.load(
    "models/trained_model.pkl"
)

# ==================================================
# STREAMLIT UI
# ==================================================

st.title("Distillation Soft Sensor")

st.write(
    "AI-Based Ethanol Purity Prediction Dashboard"
)

# ==================================================
# USER INPUTS
# ==================================================

reflux = st.slider(
    "Reflux Ratio",
    1.0,
    5.0,
    2.0
)

reboiler_duty = st.slider(
    "Reboiler Duty",
    40000,
    80000,
    55000
)

# ==================================================
# CREATE INPUT DATA
# ==================================================

input_data = pd.DataFrame({
    'Reflux': [reflux],
    'Reboiler Duty': [reboiler_duty]
})

# ==================================================
# PREDICTION
# ==================================================

prediction = model.predict(input_data)

# ==================================================
# DISPLAY RESULT
# ==================================================

st.subheader(
    "Predicted Ethanol Purity"
)

st.success(
    f"{prediction[0]:.2f} %"
)

# ==================================================
# DISPLAY INPUTS
# ==================================================

st.subheader(
    "Selected Operating Conditions"
)

st.write(
    "Reflux Ratio:",
    reflux
)

st.write(
    "Reboiler Duty:",
    reboiler_duty
)