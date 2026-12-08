import requests

# resp = requests.get("https://api.ipify.org?format=json")
resp = requests.get("https://www.baidu.com/?tn=68018901_16_pg")
print(resp.json())
