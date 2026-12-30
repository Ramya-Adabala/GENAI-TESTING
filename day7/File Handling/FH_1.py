import json 

test_cases = [
    {
        "id": "TC_001",
        "title": "Verify whether the login is successful",
        "preconditions": "Chrome Browser",
        "steps": "Open the URL -- click on the login page -- insert valid login data -- click on the login button",
        "expected": "Login success"
    },
    {
        "id": "TC_002",
        "title": "Verify login with invalid username",
        "preconditions": "Chrome Browser and login page is open",
        "steps": "Open the URL -- click on the login page -- enter an invalid username and valid password -- click on the login button",
        "expected": "Appropriate error message should be displayed"
    },
    {
        "id": "TC_003",
        "title": "Verify login with invalid password",
        "preconditions": "Chrome Browser and login page is open",
        "steps": "Open the URL -- click on the login page -- enter a valid username and invalid password -- click on the login button",
        "expected": "Login should fail with an error message"
    },
    {
        "id": "TC_004",
        "title": "Verify login with empty fields",
        "preconditions": "Chrome Browser and login page is open",
        "steps": "Open the URL -- click on the login page -- leave the username and password fields empty -- click on the login button",
        "expected": "Required field validation messages should be displayed"
    },
    {
        "id": "TC_005",
        "title": "Verify password masking",
        "preconditions": "Chrome Browser and login page is open",
        "steps": "Open the URL -- click on the login page -- enter a password in the password field",
        "expected": "Password characters should be hidden"
    }
]

# Store the data in json file --- dump keyword

with open("test1.json","w") as f :
    json.dump(test_cases,f,indent = 2) #indent refers to number of spaces

print("Data saved Successfully")


#Load the data from the file

with open("test1.json","r") as f :
    loaded_data = json.load(f)

#display the loaded data

print("ID : ",loaded_data[1]["id"])
print("title : ",loaded_data[1]["title"])
print("Complete data : ",loaded_data[3])
