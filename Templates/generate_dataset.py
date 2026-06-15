import pandas as pd
import random

drugs = ["Warfarin","Aspirin","Metformin","Insulin","Atorvastatin","Clarithromycin"]
liver_status = ["Normal","Moderate","Severe"]
kidney_status = ["Normal","Low"]
food_types = ["Normal","Alcohol","Grapefruit"]

data = []

for i in range(1000):
    liver = random.choice(liver_status)
    kidney = random.choice(kidney_status)
    food = random.choice(food_types)

    if liver == "Severe" or food == "Alcohol":
        risk = "High"
    elif kidney == "Low":
        risk = "Medium"
    else:
        risk = "Low"

    data.append([
        f"P{i+1}",
        random.randint(50,80),
        random.choice(["M","F"]),
        random.choice(drugs),
        random.choice(drugs),
        random.randint(5,500),
        random.randint(5,500),
        liver,
        kidney,
        food,
        risk
    ])

df = pd.DataFrame(data, columns=[
    "Patient_ID","Age","Gender","Drug_A","Drug_B",
    "Dosage_A_mg","Dosage_B_mg",
    "Liver_Function","Kidney_Function",
    "Food_Intake","Interaction_Risk"
])

df.to_csv("pharma_fog_dataset.csv", index=False)

print("Dataset Generated Successfully!")