import requests
# api endpoint
url="https://geocoding-api.open-meteo.com/v1/search"
city=input("Enter your city")
params={
    "name":city,
    "count":1,
    "language":"en",
    "format":"json"

}
response=requests.get(url,params=params,timeout=10)
print("Status code:",response.status_code)
data=response.json()
print(data)
latitude = data["results"][0]["latitude"]
longitude = data["results"][0]["longitude"]

print("Latitude:", latitude)
print("Longitude:", longitude)