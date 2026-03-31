import requests

# URL of your running AI agent
url = "http://127.0.0.1:8080/ask"

# The question you want to ask
data = {"query": "Tell me about tiger"}

# Send POST request
response = requests.post(url, json=data)

# Print the answer
print(response.json())