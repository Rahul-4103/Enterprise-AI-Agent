import requests

url="http://localhost:11434/api/generate"

prompt=input("Enter your prompt:")

payload={
    'model':"qwen3:4b",
    'prompt':prompt,
    'stream':False,
    'think':False,
    "options": {
        "num_predict": 100,
        "num_ctx": 2048
    }
}

response=requests.post(url, json=payload, timeout=300)

if response.status_code == 200:
    data = response.json()
    print(data['response'])

else:
    print("Error:", response.status_code, response.text)