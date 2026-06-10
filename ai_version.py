import streamlit as st
from openai import OpenAI

# ==========================
# OpenRouter Configuration
# ==========================

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

# ==========================
# Page Configuration
# ==========================

st.set_page_config(
    page_title="AI Internship Mentor Pro",
    page_icon="🤖"
)

# ==========================
# UI
# ==========================

st.title("🤖 AI Internship Mentor Pro")

st.write(
    "Get personalized internship guidance, project ideas, "
    "learning roadmaps, and interview preparation."
)

name = st.text_input(
    "Your Name"
)

skills = st.text_area(
    "Current Skills",
    placeholder="Python, Java, DBMS, GitHub, HTML, CSS"
)

target_role = st.selectbox(
    "Target Role",
    [
        "AI Intern",
        "Python Developer",
        "Web Developer",
        "Java Developer",
        "Data Analyst"
    ]
)

experience = st.selectbox(
    "Experience Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# ==========================
# Button
# ==========================

if st.button("Generate AI Career Report"):

    prompt = f"""
You are an expert career mentor.

Student Name: {name}

Current Skills:
{skills}

Target Role:
{target_role}

Experience Level:
{experience}

Generate:

1. Skill Analysis

2. Missing Skills

3. Three Recommended Projects

4. 30-Day Learning Roadmap

5. Internship Preparation Tips

6. 10 Interview Questions

7. Resume Improvement Suggestions

Use proper headings and bullet points.
"""

    with st.spinner("Generating personalized roadmap..."):

        try:

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )

            st.success("Report Generated Successfully!")

            st.markdown(
                response.choices[0].message.content
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# ==========================
# Footer
# ==========================

st.markdown("---")

st.caption(
    "Built using Python, Streamlit, OpenRouter, and LLMs"
)