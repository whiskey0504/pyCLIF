import yaml
import json
import os

# Get the directory of the current file
current_dir = os.path.dirname(__file__)

# Read VitalsModel.yaml from the same directory
yaml_file_path = os.path.join(current_dir, 'VitalsModel.yaml')
json_file_path = os.path.join(current_dir, 'VitalsModel.json')

# Load YAML file
with open(yaml_file_path, 'r') as file:
    vitals_model_yaml = yaml.safe_load(file)

# Load JSON file
with open(json_file_path, 'r') as file:
    vitals_model_json = json.load(file)

print("YAML structure:")
print(vitals_model_yaml)
print("\nJSON structure:")
print(vitals_model_json)

# Test if they have the same dict structure
print(f"\nAre the structures identical? {vitals_model_yaml == vitals_model_json}")

# If they're not identical, let's see what the differences are
if vitals_model_yaml != vitals_model_json:
    print("\nDifferences found. Checking keys...")
    yaml_keys = set(vitals_model_yaml.keys())
    json_keys = set(vitals_model_json.keys())
    
    if yaml_keys != json_keys:
        print(f"Key differences - YAML only: {yaml_keys - json_keys}")
        print(f"Key differences - JSON only: {json_keys - yaml_keys}")
    else:
        print("Keys are the same, checking values...")
        for key in yaml_keys:
            if vitals_model_yaml[key] != vitals_model_json[key]:
                print(f"Value difference in key '{key}':")
                print(f"  YAML: {vitals_model_yaml[key]}")
                print(f"  JSON: {vitals_model_json[key]}")
