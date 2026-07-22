import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://api.github.com/users/" + sys.argv[1])
print(json.dumps(response.json()))