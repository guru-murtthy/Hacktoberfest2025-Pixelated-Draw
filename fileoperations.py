import json
import csv

def read_json(filepath: str) -> dict:
    """Read JSON file and return dictionary"""
    with open(filepath, 'r') as f:
        return json.load(f)

def write_json(filepath: str, data: dict):
    """Write dictionary to JSON file"""
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

def csv_to_dict(filepath: str) -> list:
    """Convert CSV file to list of dictionaries"""
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        return list(reader)

def dict_to_csv(filepath: str, data: list, fieldnames: list):
    """Write list of dictionaries to CSV file"""
    with open(filepath, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

# Usage
data = {'name': 'John', 'age': 25, 'city': 'Bangalore'}
write_json('data.json', data)
loaded_data = read_json('data.json')
print(loaded_data)
