import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Load courses
with open("courses.json", "r") as f:
    courses = json.load(f)

# Load students
with open("student_profiles.json", "r") as f:
    students = json.load(f)

print("\nAvailable Students:\n")

for i, student in enumerate(students):
    print(f"{i+1}. {student['name']} - {student['goal']}")

choice = int(input("\nSelect a student (1-4): "))

student = students[choice - 1] # Sudeep

system_prompt = """
You are a Course Recommendation Agent.

Analyze:
- Student background
- Current skills
- Career goal

Identify skill gaps.

Recommend an ordered learning path using ONLY courses from the provided catalog.

For every course explain:
- Why it is recommended
- Skills gained

Provide:
1. Student Summary
2. Skill Gap Analysis
3. Learning Path
4. Career Readiness Summary
"""

user_prompt = f"""
Student Profile:
{student}

Course Catalog:
{courses}
"""

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
)

output = response.choices[0].message.content

print(output)

with open("recommendation_output.txt", "w", encoding="utf-8") as f:
    f.write(output)

print("\nRecommendation saved successfully!")
output = response.choices[0].message.content

with open("recommendation_output.txt", "w", encoding="utf-8") as f:
    f.write(output)

print("\nRecommendation saved successfully!")