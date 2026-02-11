import requests
import time

time.sleep(0)  # wait for Flask server to start

url = "http://127.0.0.1:5000/start"
response = requests.post(url)

print("Auto Start Response:", response.text)
