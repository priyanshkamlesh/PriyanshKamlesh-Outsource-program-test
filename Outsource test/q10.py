"""". API Task: (5 Marks)
• Call this API:
https://jsonplaceholder.typicode.com/users
• Check status code == 200 before processing
• Print Name, Email, Phone of ALL users
• Save all user data to 'users.json'
• Print total number of users fetched
• Handle all exceptions properly"""

import json
import requests

url = "https://jsonplaceholder.typicode.com/users"

res = requests.get(url)
if res.status_code == 200:
    users = res.json()

    for user in users:
        print("Name : " , user["name"])
        print("Emails : " , user['email'])
        print("Phone : ", user['phone'])

    with open("users.json", "w") as file :
        json.dump(users , file , indent=4)
    
    print("Total no. of users fetche : ",len(users))
else :
    print("Error : Status code is" , res.status_code)
