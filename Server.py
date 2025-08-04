import requests

r = requests.get("https://romstill.ro")
print("romstill" in r.text)