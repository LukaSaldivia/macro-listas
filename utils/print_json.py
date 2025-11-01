import json

def print_json(data):
    """Pretty print JSON data."""
    print(json.dumps(data, indent=4))