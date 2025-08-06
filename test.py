import requests

#url = "https://llm.royalcapitalbd.com/generate?prompts=hi"

url = "https://llm.royalcapitalbd.com/generate?prompts=hi"
#url = "http://127.0.0.1:8000"

#url = "http://103.139.236.63:9000/generate?prompts=hi"

headers = {
    "x-api-key": "dipankar",
    "Content-Type": "application/json"
}

response = requests.post(url, headers=headers)

#print("Status Code:", response.status_code)
#print("Raw Response:", response.text)  # Print the raw response

try:
    print(response.json())
except requests.exceptions.JSONDecodeError as e:
    print("JSON Decode Error:", e)
