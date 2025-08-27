import json   # library to work with JSON files
# Step 1: Create the health data
health_data = {
    "vaccination": {
        "polio": "0-5 years",
        "measles": "9-12 months",
        "covid": "18+ booster",
        "hepatitis": "Birth dose + 6, 10, 14 weeks",
        "tetanus": "Pregnant women single dose"
    },
    "outbreaks": [
        "Dengue alert in Delhi",
        "Cholera cases rising in Mumbai"
    ]
}
# Step 2: Save data into a JSON file
with open("health_data.json", "w") as f:
    json.dump(health_data, f, indent=4)  # indent=4 makes it look neat

print("✅ JSON file 'health_data.json' created successfully!\n")

# Step 3: Read JSON file back
with open("health_data.json", "r") as f:
    data = json.load(f)

print("📂 Reading data back from JSON file:")
print(json.dumps(data, indent=4))  # pretty print

# Step 4: Access specific values
print("\n🔹 Vaccination Schedules:")
for vaccine, schedule in data["vaccination"].items():
    print(f" - {vaccine.capitalize()} : {schedule}")

print("\n🔹 Outbreak Alerts:")
for alert in data["outbreaks"]:
    print(f" - {alert}")
