import requests

response = requests.get("https://api.github.com/users/sameerah2025cse")
data = response.json()
print(data["login"])
print(data["public_repos"])