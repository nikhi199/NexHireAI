import urllib.request
import json

url = "http://localhost:11434/api/generate"

data = {
    "model": "llama3.2:1b",
    "prompt": "Explain Python in simple English.",
    "stream": False
}

json_data = json.dumps(data).encode("utf-8")

request = urllib.request.Request(
    url,
    data=json_data,
    headers={"Content-Type": "application/json"}
)

try:
    response = urllib.request.urlopen(request)
    result = json.loads(response.read().decode("utf-8"))

    print("AI Response:")
    print(result["response"])

except Exception as e:
    print("Error:", e)