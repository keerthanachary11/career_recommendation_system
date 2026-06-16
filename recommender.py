from groq import Groq
import json
import os

def get_career_recommendations(student_profile: dict, careers_data: dict) -> str:
    """
    Send student profile to Groq API and get career recommendations.

    Args:
        student_profile: Dictionary containing student's skills, interests, etc.
        careers_data: The full careers dataset loaded from careers_data.json

    Returns:
        A formatted markdown string with career recommendations.
    """

    # Configure Groq client with API key from environment variable
    client = Groq(api_key="your-actual-key")

    # Prepare careers summary for the prompt
    careers_summary = []
    for career in careers_data["careers"]:
        careers_summary.append({
            "title": career["title"],
            "description": career["description"],
            "required_skills": career["required_skills"],
            "matching_interests": career["matching_interests"],
            "work_style": career["work_style"],
            "key_tools": career["key_tools"],
            "growth_potential": career["growth_potential"],
            "difficulty_level": career["difficulty_level"],
            "salary_range": career["salary_range"],
            "learning_roadmap": career["learning_roadmap"]
        })

    prompt = f"""
You are CareerIQ, an expert career counselor specializing in tech careers for students.

A student has completed a career assessment. Based on their profile and the available tech career options, recommend the TOP 3 most suitable careers for them.

## Student Profile:
- Name: {student_profile['name']}
- Education: {student_profile['education']}
- Skills: {', '.join(student_profile['skills'])}
- Interests: {', '.join(student_profile['interests'])}
- Work Style: {student_profile['work_style']}
- Experience Level: {student_profile['experience_level']}
- Career Priority: {student_profile['salary_priority']}

## Available Tech Careers:
{json.dumps(careers_summary, indent=2)}

## Your Task:
Analyze the student's profile carefully and recommend the TOP 3 best-fit careers. For each career:

1. Explain WHY it's a great match for this specific student (mention their specific skills and interests)
2. Give a match score out of 10
3. List 3 skills they already have that are relevant
4. List 2-3 skills they should develop next
5. Give a personalized first step they can take TODAY to start

## Output Format:
Use clear markdown formatting with emojis to make it engaging and easy to read for a student.
Structure your response exactly like this for each career:

---
## 🥇 #1 Best Match: [Career Title] — Match Score: X/10

**Why this fits you:** [2-3 sentences explaining the match based on THEIR specific profile]

**Your existing strengths for this role:**
- [Skill they have]
- [Skill they have]
- [Skill they have]

**Skills to develop next:**
- [Skill to learn]
- [Skill to learn]

**Your first step today:** [One specific, actionable thing they can do today]

**Growth Potential:** [from data] | **Salary Range (Entry):** [from data]

---

(Repeat for #2 and #3 with 🥈 and 🥉)

---

## 💬 Personal Note from CareerIQ:
[Write 2-3 warm, encouraging sentences addressing the student by first name, highlighting their unique strengths and motivating them.]

Be specific, warm, encouraging, and use the student's actual skills and interests in your explanations — never give generic advice.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=2000
    )

    return response.choices[0].message.content
