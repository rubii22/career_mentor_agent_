from agents.tool import function_tool

@function_tool("get_career_roadmap")
def get_career_roadmap(field: str) -> str:
    """
    Returns a detailed roadmap for a given career field.
    """
    return f"""
Roadmap for {field}:

🔹 Beginner Level:
- Learn fundamentals of {field}
- Take free online courses (Coursera, edX)
- Work on 1-2 small projects

🔹 Intermediate Level:
- Master core tools and frameworks
- Build 2–3 real-world projects
- Create a GitHub portfolio

🔹 Advanced Level:
- Contribute to open-source
- Take internships or freelance projects
- Prepare for industry certifications and interviews
"""
