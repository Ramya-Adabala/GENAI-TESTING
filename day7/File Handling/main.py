# file handling in python ---- using python's JSON module 

# import required modules
import json

# create the data

test_cases = {
    "id" : "TC_001",
    "title" : "Verify whether the login is successfull",
    "preconditions" : "Chrome Browser",
    "steps" : "Open the url--click on the login page -- insert the data -- check the data",
    "expected" : "login success"
    }

# Store the data in json file --- dump keyword

with open("test.json","w") as f :
    json.dump(test_cases,f,indent = 2) #indent refers to number of spaces

print("Data saved Successfully")


#Load the data from the file

with open("test.json","r") as f :
    loaded_data = json.load(f)

#display the loaded data

print("ID : ",loaded_data["id"])
print("Title : ",loaded_data["title"])
print("Expected : ",loaded_data["expected"])



