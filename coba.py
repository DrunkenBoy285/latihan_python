import json

with open("menu.json", "r") as file:
    data = json.load(file)

print(json.dumps(data, indent=4))