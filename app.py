import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import get_all_students,get_student_average

load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


tools=[get_student_average,get_all_students]

#start conversation
response=client.models.generate_content(
    model="gemini-3.6-flash",contents="What is Isaacs average score and display all students?",config=types.GenerateContentConfig(tools=tools)
)

print(response.text)