# Riga Student Cost Analysis & Prediction

This project analyzes and models the monthly living costs of students in Riga, Latvia. The goal is to understand key factors affecting student expenses (such as rent, food, transportation, and distance to campus) and to build a simple machine learning model that can predict monthly costs based on these features.

## 📌 Project Objectives
- Create a structured dataset simulating student living expenses
- Perform Exploratory Data Analysis (EDA)
- Visualize relationships between key variables
- Build and evaluate a predictive machine learning model
- Estimate monthly living costs for hypothetical students

## 🛠 Technologies Used
- **Python**
- **Pandas** – Data processing and analysis  
- **Matplotlib** – Data visualization  
- **Scikit-learn** – Machine learning (Linear Regression)

## 📂 Project Structure
Riga_student_cost_analysis/
│
├── create_dataset.py        # Generates the synthetic dataset
├── eda_analysis.py         # Exploratory Data Analysis and visualizations
├── ml_model.py             # Machine learning prediction model
├── riga_student_costs.csv  # Dataset used in the project
│
├── avg_cost_by_housing.png
├── distance_vs_transport.png
└── rent_vs_monthly_cost.png

## 📊 What Was Done (Methodology)
### 1️⃣ Dataset Creation
A structured dataset was created containing:
- Rent
- Food expenses
- Dining out expenses
- Transportation costs
- Distance to campus
- Housing type
- Total monthly cost

### 2️⃣ Exploratory Data Analysis (EDA)
Key analyses and visualizations include:
- Rent vs Monthly Cost
- Distance vs Transportation Cost
- Average Monthly Cost by Housing Type

### 3️⃣ Machine Learning Model
A **Linear Regression model** was trained to predict monthly living costs based on:
- Rent  
- Food  
- Dining out  
- Transportation  
- Distance  
- Housing type  

Model evaluation metrics:
- Mean Absolute Error (MAE)
- R-squared Score
## ▶️ How to Run the Project

1. Clone this repository:
```bash
git clone https://github.com/kubrainanc/riga-student-cost-analysis.git
pip install pandas matplotlib scikit-learn
python create_dataset.py
python eda_analysis.py
python ml_model.py
## 👩‍💻 Author
Kübra İnanç  
Data Engineering / Telecommunications Student  
Riga Technical University
