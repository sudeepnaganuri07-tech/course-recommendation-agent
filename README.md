# Course Recommendation Agent

## Overview
This AI-powered Course Recommendation Agent generates personalized learning paths based on a student's background, current skills, and career goals.

## Features
- Student Profile Analysis
- Skill Gap Identification
- Personalized Learning Path
- Career Readiness Summary
- Interactive Student Selection
- Output Saving to File

## Technologies Used
- Python
- Groq API
- Llama 3.3 70B Model
- JSON

## Project Structure

course-recommendation-agent/

├── app.py

├── courses.json

├── student_profiles.json

├── recommendation_output.txt

├── requirements.txt

├── README.md

└── .env

## Installation

```bash
pip install -r requirements.txt
```

## Configure API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

## Run the Project

```bash
python app.py
```

## Sample Student Profiles

1. AI Engineer
2. Data Scientist
3. Full Stack Developer
4. Data Analyst

## Design Decisions

- Used JSON files for simplicity.
- Used Groq Llama 3.3 for fast AI responses.
- Implemented skill-gap analysis and course recommendations.
- Focused on explainable recommendations.

## Limitations

- Small predefined course catalog.
- No web interface.
- Recommendations depend on LLM reasoning.

## Future Improvements

- Streamlit Web UI
- Larger course database
- Progress tracking
- Dynamic course fetching
## Sample Output

### Input Profile
Name: Rahul
Background: BCA Student
Skills: Python
Goal: Data Scientist

### Output
- Skill Gap Analysis
- Recommended Learning Path
- Career Readiness Summary