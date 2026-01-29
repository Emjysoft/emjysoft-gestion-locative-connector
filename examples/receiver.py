# receiver.py
# Python example for receiving the JSON file path as an argument and reading the data
# Plugin: Emjysoft Rental Management Plugin Connector
#
# Requires Emjysoft Rental Management version 22 or higher
# https://www.emjysoft.com/logiciel-gestion-locative/

import sys
import json
import os

def main():
    if len(sys.argv) < 2:
        print("Usage: receiver.py <path_to_json>")
        sys.exit(1)
    
    json_path = sys.argv[1]

    if not os.path.isfile(json_path):
        print(f"File not found: {json_path}")
        sys.exit(2)

    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print("Received JSON data:")
        print(json.dumps(data, indent=4))
        sys.exit(0)
    except Exception as e:
        print(f"Error reading JSON: {e}")
        sys.exit(3)

if __name__ == "__main__":
    main()
