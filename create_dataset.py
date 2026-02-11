import pandas as pd

# ---------------------------------------------------------
# COLUMNS DESCRIPTION:
# Rent (€)        -> Monthly rent cost
# Food (€)        -> Monthly grocery expenses
# Dining_Out (€)  -> Monthly spending on eating outside
# Transport (€)   -> Monthly transportation cost
# Distance_km     -> Distance from accommodation to RTU
# Housing_Type    -> Type of accommodation
# Monthly_Cost (€)-> Total estimated monthly living cost
# ---------------------------------------------------------

data = [
    # ===========================
    # RTU DORM (CAMPUS) STUDENTS
    # ===========================

    # Campus_Dorm_Shared -> 270€ rent (two students per room)
    # Low transport because campus is within walking distance

    [270, 300, 50, 30, 0.4, "Campus_Dorm_Shared", 650],  
    # Rent: 270 | Food: 300 | Dining_Out: 50 | Transport: 30 | Distance: 0.4 km | Total: 650

    [270, 290, 45, 40, 0.6, "Campus_Dorm_Shared", 645],
    # Rent: 270 | Food: 290 | Dining_Out: 45 | Transport: 40 | Distance: 0.6 km | Total: 645

    [270, 320, 55, 35, 0.5, "Campus_Dorm_Shared", 680],
    # Rent: 270 | Food: 320 | Dining_Out: 55 | Transport: 35 | Distance: 0.5 km | Total: 680

    [270, 310, 40, 25, 0.3, "Campus_Dorm_Shared", 645],
    # Rent: 270 | Food: 310 | Dining_Out: 40 | Transport: 25 | Distance: 0.3 km | Total: 645

    # Campus_Dorm_Solo -> 490€ rent (single student in a double room)
    # Still campus-based, but higher rent

    [490, 300, 50, 30, 0.4, "Campus_Dorm_Solo", 870],
    # Rent: 490 | Food: 300 | Dining_Out: 50 | Transport: 30 | Distance: 0.4 km | Total: 870

    [490, 330, 60, 45, 0.7, "Campus_Dorm_Solo", 925],
    # Rent: 490 | Food: 330 | Dining_Out: 60 | Transport: 45 | Distance: 0.7 km | Total: 925

    [490, 290, 45, 25, 0.2, "Campus_Dorm_Solo", 850],
    # Rent: 490 | Food: 290 | Dining_Out: 45 | Transport: 25 | Distance: 0.2 km | Total: 850

    [490, 340, 55, 50, 0.8, "Campus_Dorm_Solo", 935],
    # Rent: 490 | Food: 340 | Dining_Out: 55 | Transport: 50 | Distance: 0.8 km | Total: 935

    # ===========================
    # PRIVATE DORM SOLO STUDENTS
    # ===========================

    [450, 300, 40, 180, 1.5, "Private_Dorm_Solo", 970],
    # Higher transport cost due to distance from campus

    [480, 310, 55, 200, 1.8, "Private_Dorm_Solo", 1045],

    [519, 325, 50, 240, 2.0, "Private_Dorm_Solo", 1134],  # <-- YOUR DATA

    [560, 340, 60, 260, 2.5, "Private_Dorm_Solo", 1220],

    [610, 350, 70, 280, 3.2, "Private_Dorm_Solo", 1310],

    [500, 320, 45, 210, 1.7, "Private_Dorm_Solo", 1075],

    [580, 360, 65, 300, 3.5, "Private_Dorm_Solo", 1305],

    [650, 370, 75, 290, 4.0, "Private_Dorm_Solo", 1385],

    # ===========================
    # SHARED FLAT STUDENTS
    # ===========================

    [260, 270, 50, 80, 1.2, "Shared_Flat", 660],

    [300, 290, 60, 100, 1.8, "Shared_Flat", 750],

    [350, 310, 70, 120, 2.5, "Shared_Flat", 850],

    [280, 280, 45, 90, 1.5, "Shared_Flat", 695],

    [320, 300, 65, 110, 2.2, "Shared_Flat", 795],

    [370, 330, 75, 140, 3.0, "Shared_Flat", 915],

    [420, 340, 80, 150, 4.5, "Shared_Flat", 990],

    [450, 350, 85, 160, 5.0, "Shared_Flat", 1045],
]

columns = [
    "Rent",
    "Food",
    "Dining_Out",
    "Transport",
    "Distance_km",
    "Housing_Type",
    "Monthly_Cost",
]

# Create DataFrame
df = pd.DataFrame(data, columns=columns)

# Save dataset as CSV file
df.to_csv("riga_student_costs.csv", index=False)

print("Dataset successfully created and saved as 'riga_student_costs.csv'.")
print(df.head())