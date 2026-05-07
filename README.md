# 🚀 AI-Based Soft Sensor for Distillation Column Quality Prediction

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![DWSIM](https://img.shields.io/badge/DWSIM-Process%20Simulation-green)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Chemical Engineering](https://img.shields.io/badge/Chemical%20Engineering-AI%20Application-purple)

---

# 📌 Project Overview

This project presents an **AI/ML-based soft sensor** for predicting ethanol purity in an ethanol-water distillation column using machine learning techniques.

The distillation process was simulated using **DWSIM**, and multiple operating conditions were used to generate process datasets for training predictive machine learning models.

The project combines:

- ⚗️ Chemical Process Simulation
- 🤖 Machine Learning
- 📊 Process Optimization
- 🖥️ Interactive Dashboard Development

The developed system predicts:

# ✅ Distillate Ethanol Purity

using real-time process operating conditions such as:
- Reflux Ratio
- Reboiler Duty
- Temperature
- Pressure
- Feed Flow Rate

---

# 🏭 Industrial Relevance

Soft sensors are widely used in:

- Oil Refineries
- Petrochemical Industries
- Chemical Manufacturing Plants
- Pharmaceutical Industries
- Process Automation Systems

## Benefits of Soft Sensors

✅ Real-time quality prediction  
✅ Reduced laboratory dependency  
✅ Energy optimization  
✅ Faster decision-making  
✅ Improved process control  
✅ Reduced operational cost  

---

# ❗ Problem Statement

Real-time measurement of distillation product purity is often:
- expensive,
- time-consuming,
- and dependent on laboratory analysis.

Industries require:
- faster product quality estimation,
- better process optimization,
- and intelligent monitoring systems.

This project addresses the problem by developing an AI-based predictive model capable of estimating ethanol purity directly from process operating data.

---

# 🎯 Objectives

The major objectives of this project are:

✅ Simulate ethanol-water distillation using DWSIM  
✅ Generate process datasets under varying operating conditions  
✅ Train machine learning models for purity prediction  
✅ Evaluate model performance  
✅ Analyze energy vs purity tradeoffs  
✅ Develop an interactive Streamlit dashboard  

---

# 🏗️ Project Workflow

```text
DWSIM Simulation
        ↓
Dataset Generation
        ↓
Data Preprocessing
        ↓
Machine Learning Models
        ↓
Model Evaluation
        ↓
Optimization Analysis
        ↓
Streamlit Dashboard
        ↓
Real-Time Purity Prediction
```

---

# 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Process Simulation | DWSIM |
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Visualization | Matplotlib |
| Dashboard | Streamlit |

---

# ⚗️ Distillation Column Simulation

The ethanol-water distillation process was simulated using **DWSIM**.

## System Details

### Feed Mixture
- Ethanol
- Water

### Thermodynamic Package
- NRTL (Non-Random Two Liquid)

The NRTL model is suitable for highly non-ideal systems like ethanol-water mixtures.

---

## Distillation Column Components

- Feed Stream
- Distillation Column
- Condenser
- Reboiler
- Distillate Stream
- Bottoms Stream

---
## DWSIM Distillation Flowsheet

The ethanol-water distillation process was modeled and simulated using DWSIM.

The simulation includes:
- Feed stream
- Distillation column
- Condenser
- Reboiler
- Distillate stream
- Bottoms stream

The flowsheet below shows the complete distillation setup used for dataset generation and machine learning analysis.

![DWSIM Flowsheet](images/dwsim_flowsheet.png)

---
## Operating Variables

| Variable | Typical Range |
|---|---|
| Reflux Ratio | 1 – 5 |
| Temperature | 70 – 90 °C |
| Pressure | 1 – 2 atm |
| Feed Flow Rate | 50 – 150 kmol/hr |

---

# 📊 Dataset Generation

Multiple operating conditions were simulated to generate process datasets for machine learning.

## Input Variables

- Reflux Ratio
- Reboiler Duty
- Feed Temperature
- Pressure
- Feed Flow Rate

## Output Variable

- Distillate Ethanol Purity

---

## Example Dataset

| Temp | Pressure | Reflux | Feed Flow | Reboiler Duty | Purity |
|---|---|---|---|---|---|
| 78 | 101325 | 1 | 27.78 | 42000 | 65 |
| 78 | 101325 | 2 | 27.78 | 55317 | 78 |
| 78 | 101325 | 3 | 27.78 | 62000 | 85 |
| 78 | 101325 | 4 | 27.78 | 69000 | 91 |
| 78 | 101325 | 5 | 27.78 | 76000 | 95 |

The dataset was exported as:

```text
distillation_data.csv
```

---

# 🤖 Machine Learning Models

The following regression models were implemented:

## 1️⃣ Linear Regression
Used as a baseline regression model.

## 2️⃣ Random Forest Regressor
Used to capture nonlinear relationships between operating conditions and purity.

## 3️⃣ XGBoost Regressor
Used for advanced gradient boosting-based prediction.

---

# 📌 Why Regression?

Purity prediction is a:
# continuous numerical prediction problem

Therefore:
# regression algorithms are suitable.

---

# 🧹 Data Preprocessing

The dataset was preprocessed before model training.

## Preprocessing Steps

✅ Missing value checking  
✅ Feature selection  
✅ Correlation analysis  
✅ Train-test split  
✅ Data formatting  

---

# 📈 Model Evaluation

The following evaluation metrics were used:

| Metric | Purpose |
|---|---|
| MAE | Average prediction error |
| RMSE | Penalizes large errors |
| R² Score | Measures model fitting quality |

---

## Model Performance

| Model | MAE |
|---|---|
| Linear Regression | 2.88 |
| Random Forest | 2.10 |
| XGBoost | 13.00 |

---

# 📊 Correlation Heatmap

![Correlation Heatmap](images/correlation_heatmap.png)

---

# ⚡ Optimization Analysis

The project also investigates:
# Purity vs Energy Tradeoff

## Key Insights

- Increasing reflux ratio improves purity
- Higher purity increases reboiler duty
- Industrial optimization requires balancing:
  - product quality
  - energy consumption

---

# 📉 Reflux Ratio vs Purity

![Reflux vs Purity](images/reflux_vs_purity.png)

---

# ⚡ Energy Consumption vs Purity

![Energy vs Purity](images/energy_vs_purity.png)

---

# 🖥️ Streamlit Dashboard

An interactive Streamlit dashboard was developed for real-time purity prediction.

## Dashboard Features

✅ User input sliders  
✅ Real-time purity prediction  
✅ Interactive visualization  
✅ Operating condition display  
✅ Soft sensor functionality  

---

# 📸 Dashboard Preview

![Dashboard](images/dashboard.png)

---

# 📂 Project Folder Structure

```text
AI-Based-Distillation-Soft-Sensor/
│
├── data/
│   └── distillation_data.csv
│
├── images/
│   ├── correlation_heatmap.png
│   ├── dwsim_flowsheet.png
│   ├── energy_vs_purity.png
│   ├── reflux_scatter_plot.png
│   ├── reflux_vs_purity.png
│   └── dashboard.png
│
├── models/
│   └── trained_model.pkl
│
├── notebooks/
│
├── .gitignore
├── app.py
├── main.py
├── preprocessing.py
├── ml_models.py
├── optimization.py
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/devsivv/AI-Based-Distillation-Soft-Sensor.git
```

---

## Navigate to Project Directory

```bash
cd AI-Based-Distillation-Soft-Sensor
```

---

## Install Required Packages

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run the Project

## Step 1 — Train Machine Learning Model

```bash
python ml_models.py
```

This generates:

```text
models/trained_model.pkl
```

---

## Step 2 — Launch Streamlit Dashboard

```bash
streamlit run app.py
```

---

## Step 3 — Open Browser

```text
http://localhost:8501
```

---

# 🚀 Future Improvements

Potential future enhancements include:

- Deep Learning Models
- Digital Twin Integration
- Reinforcement Learning Optimization
- Real-Time Industrial Deployment
- IoT Sensor Integration
- Online Optimization
- Advanced Process Control

---

# 🎓 Learning Outcomes

This project demonstrates:

✅ Process simulation skills  
✅ Machine learning implementation  
✅ Process optimization  
✅ Data preprocessing  
✅ Dashboard deployment  
✅ AI applications in chemical engineering  

---

# 💼 Resume-Worthy Skills

- Chemical Process Simulation
- Distillation Column Modeling
- DWSIM
- Machine Learning
- Random Forest
- XGBoost
- Python Programming
- Streamlit Dashboard Development
- Data Analysis
- Process Optimization
- Industrial AI Applications

---

# ✅ Conclusion

This project successfully demonstrates the integration of:
# Chemical Engineering + Artificial Intelligence

for real-time distillation column quality prediction.

By combining:
- DWSIM simulation,
- machine learning,
- optimization analysis,
- and interactive dashboard development,

the project showcases how AI can be applied to industrial process systems for intelligent monitoring and decision-making.

The project highlights the growing importance of:
- digitalization,
- soft sensors,
- and AI-driven optimization

in modern process industries.

---

# 📜 License

This project is intended for educational and research purposes.

---

# 👨‍💻 Author

**Shivam Dubey**

Chemical Engineering + AI/ML Enthusiast

---

# ⭐ If you found this project useful, consider giving it a star!