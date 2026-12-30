import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="""Assume that you are an experienced QA Engineer and now generate me the 10 test cases of an college AI chatbot ,
    output the results in the json format as given. 
    json format---
        "id" : "TC_001",
        "scenario":"login page"
        "title" : "Verify whether the login is successfull",
        "preconditions" : "Chrome Browser",
        "steps" : "Open the url--click on the login page -- insert the data -- check the data",
        "expected" : login success,
        "actual_result: not run """
)

print(response.text)