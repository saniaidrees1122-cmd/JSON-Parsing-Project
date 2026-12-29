
import json

# JSON string
text = '{"city": "Lahore", "temp": 31.5, "tags": ["sunny", "hot"]}'

# JSON string to Python dictionary
data = json.loads(text)

print("City:", data["city"])
print("Temperature:", data["temp"])
print("First Tag:", data["tags"][0])

# Python dictionary
report = {
    "client": "ABC",
    "paid": True,
    "amount": 250
}

# Dictionary to JSON string
print("\nJSON Report:")
print(json.dumps(report, indent=2))

# Save JSON data to file
with open("report.json", "w") as f:
    json.dump(report, f, indent=2)

print("\nReport saved successfully!")
