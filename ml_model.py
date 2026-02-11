import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
df = pd.read_csv("riga_student_costs.csv")
import numpy as np

# Make the target more realistic by adding small random noise (simulation of real-world variability)
np.random.seed(42)
df["Monthly_Cost"] = df["Monthly_Cost"] + np.random.normal(loc=0, scale=20, size=len(df))

# Convert Housing_Type to numerical values
df = pd.get_dummies(df, columns=["Housing_Type"], drop_first=True)

# Define features (X) and target (y)
X = df.drop("Monthly_Cost", axis=1)
y = df["Monthly_Cost"]
# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create and train model
model = LinearRegression()
model.fit(X_train, y_train)
# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("===== MODEL PERFORMANCE =====")
print("Mean Absolute Error:", mae)
print("R-squared Score:", r2)
print("\n===== SAMPLE PREDICTION =====")

# Create an empty row with the exact same columns as X
sample_student = pd.DataFrame(0, index=[0], columns=X.columns)

# Fill numeric features
sample_student.loc[0, "Rent"] = 519
sample_student.loc[0, "Food"] = 325
sample_student.loc[0, "Dining_Out"] = 50
sample_student.loc[0, "Transport"] = 240
sample_student.loc[0, "Distance_km"] = 2.0

# Set the correct housing type dummy column (if it exists)
# Note: with drop_first=True, one category is the baseline and does NOT appear as a column.
housing_col = "Housing_Type_Private_Dorm_Solo"
if housing_col in sample_student.columns:
    sample_student.loc[0, housing_col] = 1

predicted_cost = model.predict(sample_student)
print("Predicted Monthly Cost:", float(predicted_cost[0]))