import requests

url="http://localhost:11434/api/tags"
#getting the response from the ollama for the model list
response=requests.get(url, timeout=10)
#getting the status code from the response
print(f"HTTP status code: ,{response.status_code}")
#converting the response into python dictionary
data = response.json()

#Extracting the installed model names
models=data.get("models",[])
model_names=[ models["name"] for models in models]

#printing each model using a loop
print("\nInstalled models:")
for name in model_names:
    print(f"- {name}")