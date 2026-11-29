import requests
# API endpoint
url= "https://dummyjson.com/users"
# Send GET request
response=requests.get(url,timeout=10)
print("Status code",response.status_code)
data=response.json()
employees=data["users"]
for employee in employees:
    print("Name:",employee["firstName"],employee["lastName"])
    print("Email:",employee["email"])
    print("Phone:",employee["phone"])
    print("__________________________________________________")
