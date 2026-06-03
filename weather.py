import urllib.request
import json

first_url= "https://api.weather.gov/points/40.1934,-85.3864"

request1=urllib.request.Request(first_url,headers={"User-Agent": "homework requirement"})
with urllib.request.urlopen(request1) as response: first_data=json.loads(response.read().decode())
forecast=first_data["properties"]["forecast"]
print(f"Forecast URL: {forecast}\n")

request2=urllib.request.Request(forecast,headers={"User-Agent": "homework requirement"})
with urllib.request.urlopen(request2) as response: second_data=json.loads(response.read().decode())
periods=second_data["properties"]["periods"]

for period in periods:
    print(f"Name: {period['name']}")
    print(f"Temperature: {period['temperature']} °F")
    print(f"Detailed Forecast: {period['detailedForecast']}")
    print("\n")

 