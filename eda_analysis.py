import pandas as pd

# Load the dataset
df = pd.read_csv("riga_student_costs.csv")

print("===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== BASIC INFO =====")
print(df.info())

print("\n===== DESCRIPTIVE STATISTICS =====")
print(df.describe())
print("\n===== AVERAGE COSTS =====")
print("Average Rent:", df["Rent"].mean())
print("Average Transport:", df["Transport"].mean())
print("Average Monthly Cost:", df["Monthly_Cost"].mean())
print("\n===== AVERAGE MONTHLY COST BY HOUSING TYPE =====")
avg_cost_by_housing = df.groupby("Housing_Type")["Monthly_Cost"].mean()
print(avg_cost_by_housing)
import matplotlib.pyplot as plt

plt.figure()
plt.scatter(df["Rent"], df["Monthly_Cost"])
plt.xlabel("Monthly Rent (€)")
plt.ylabel("Total Monthly Cost (€)")
plt.title("Rent vs Monthly Cost")
plt.tight_layout()
plt.savefig("rent_vs_monthly_cost.png")
plt.show()
plt.figure()
plt.scatter(df["Distance_km"], df["Transport"])
plt.xlabel("Distance to RTU (km)")
plt.ylabel("Monthly Transport Cost (€)")
plt.title("Distance vs Transport Cost")
plt.tight_layout()
plt.savefig("distance_vs_transport.png")
plt.show()
avg_cost_by_housing = df.groupby("Housing_Type")["Monthly_Cost"].mean()

plt.figure()
avg_cost_by_housing.plot(kind="bar")
plt.xlabel("Housing Type")
plt.ylabel("Average Monthly Cost (€)")
plt.title("Average Monthly Cost by Housing Type")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("avg_cost_by_housing.png")
plt.show()