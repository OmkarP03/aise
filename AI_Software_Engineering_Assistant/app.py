
import streamlit as st
from groq import Groq
from datetime import datetime

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Software Engineering Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==================================================
# 2. APPLICATION HEADER
# ==================================================

st.title("🤖 AI Software Engineering Assistant")

st.markdown(
    """
    An AI-powered software engineering toolkit built with
    **Python, Streamlit, and Groq API**.

    Analyze requirements, generate source code, create
    documentation, and generate unit tests.
    """
)

st.divider()

# ==================================================
# 3. SIDEBAR AND API CONFIGURATION
# ==================================================

st.sidebar.title("⚙️ Configuration")

api_key = st.sidebar.text_input(
    "Groq API Key",
    type="password",
    placeholder="Enter your Groq API key"
)

st.sidebar.caption(
    "Get your API key from console.groq.com/keys"
)

st.sidebar.markdown("---")
st.sidebar.subheader("Navigation")

tool = st.sidebar.radio(
    "Choose a tool:",
    [
        "🏠 Home",
        "📋 Requirement Analyzer",
        "💻 Code Generator",
        "📄 Documentation Generator",
        "🧪 Test Case Generator & Bug Detector"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Mini Project: AI-Assisted Software Engineering Tool"
)

MODEL = "openai/gpt-oss-120b"


# ==================================================
# 4. GROQ API FUNCTION
# ==================================================

def ask_groq(prompt, system_message):

    if not api_key.strip():
        raise ValueError(
            "Please enter your Groq API key in the sidebar."
        )

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_message
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_completion_tokens=5000
    )

    answer = response.choices[0].message.content

    if not answer:
        raise ValueError("The AI returned an empty response.")

    return answer


# ==================================================
# 5. HELPER FUNCTION FOR RESULTS
# ==================================================

def show_result(result, filename):

    st.success("Generated successfully!")

    st.markdown("### 📌 Generated Result")
    st.markdown(result)

    st.download_button(
        label="⬇️ Download Result",
        data=result,
        file_name=filename,
        mime="text/markdown",
        key=f"download_{filename}"
    )


# ==================================================
# 6. HOME PAGE
# ==================================================

if tool == "🏠 Home":

    st.subheader("Welcome to Your AI Assistant")

    st.write(
        "This application uses generative AI to support "
        "common software engineering activities."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "**📋 Requirement Analyzer**\n\n"
            "Analyze functional and non-functional requirements, "
            "identify ambiguity, and suggest acceptance criteria."
        )

        st.info(
            "**💻 Code Generator**\n\n"
            "Generate source code from a natural-language "
            "programming task."
        )

    with col2:
        st.info(
            "**📄 Documentation Generator**\n\n"
            "Generate SRS documents, user stories, and "
            "technical documentation."
        )

        st.info(
            "**🧪 Test Case Generator**\n\n"
            "Generate unit tests and identify potential bugs "
            "in Python programs."
        )

    st.markdown("### How to use")

    st.markdown(
        """
        1. Enter your Groq API key in the sidebar.
        2. Select a tool from the navigation menu.
        3. Enter your project details or source code.
        4. Click the corresponding Generate or Analyze button.
        5. Review and download the generated result.
        """
    )

    st.caption(
        "AI-generated outputs should be reviewed before "
        "being used in real projects."
    )


# ==================================================
# 7. REQUIREMENT ANALYZER
# ==================================================

elif tool == "📋 Requirement Analyzer":

    st.header("📋 AI Requirement Analyzer")

    st.write(
        "Analyze software requirements and discover "
        "missing information."
    )

    project_name = st.text_input(
        "Project Name",
        key="req_project"
    )

    requirements = st.text_area(
        "Enter Project Requirements",
        height=220,
        placeholder=(
            "Example: Students can register, search for books, "
            "borrow books, and view due dates. Librarians can "
            "manage books and student accounts."
        ),
        key="req_description"
    )

    if st.button(
        "Analyze Requirements",
        type="primary",
        key="analyze_requirements"
    ):

        if not project_name.strip() or not requirements.strip():
            st.warning(
                "Please enter both the project name and requirements."
            )

        else:

            prompt = f"""
Analyze the following software project requirements.

PROJECT NAME:
{project_name}

PROJECT REQUIREMENTS:
{requirements}

Prepare a structured report with:

1. Project overview
2. Project scope
3. Stakeholders and user roles
4. Functional requirements
5. Non-functional requirements
6. Missing or ambiguous requirements
7. System constraints and assumptions
8. Acceptance criteria
9. Questions for the project owner
10. Recommendations

Use clear professional language.
Assign identifiers such as FR-01 and NFR-01.
Clearly label assumptions and do not invent confirmed facts.
Format the report using Markdown.
"""

            try:
                with st.spinner("Analyzing requirements..."):

                    result = ask_groq(
                        prompt,
                        "You are an expert software requirements analyst."
                    )

                show_result(
                    result,
                    "requirement_analysis.md"
                )

            except Exception as e:
                st.error(f"Error: {e}")


# ==================================================
# 8. SOURCE CODE GENERATOR
# ==================================================

elif tool == "💻 Code Generator":

    st.header("💻 AI Source Code Generator")

    language = st.selectbox(
        "Select Programming Language",
        ["Python", "C++", "Java", "JavaScript"]
    )

    task = st.text_area(
        "Describe the Program",
        height=200,
        placeholder=(
            "Example: Create a student management system "
            "that can add, search, update, and delete records."
        )
    )

    additional_requirements = st.text_area(
        "Additional Requirements (Optional)",
        placeholder=(
            "Example: Use functions, validate inputs, "
            "and handle exceptions."
        )
    )

    if st.button(
        "Generate Source Code",
        type="primary",
        key="generate_code"
    ):

        if not task.strip():
            st.warning("Please describe the program you need.")

        else:

            prompt = f"""
Generate source code for the requested programming task.

LANGUAGE:
{language}

TASK:
{task}

ADDITIONAL REQUIREMENTS:
{additional_requirements or "None provided"}

Instructions:
1. Generate complete, readable code.
2. Use meaningful variable and function names.
3. Add comments where useful.
4. Handle relevant edge cases and invalid inputs.
5. Explain the solution after the code.
6. Include sample input and output where appropriate.
7. Include complexity analysis when relevant.
8. Clearly label assumptions.
9. Do not claim that the code was executed or tested.

Return the response using Markdown with the source code
inside an appropriately labelled code block.
"""

            try:
                with st.spinner("Generating source code..."):

                    result = ask_groq(
                        prompt,
                        "You are an experienced software developer."
                    )

                show_result(
                    result,
                    "generated_source_code.md"
                )

            except Exception as e:
                st.error(f"Error: {e}")


# ==================================================
# 9. DOCUMENTATION GENERATOR
# ==================================================

elif tool == "📄 Documentation Generator":

    st.header("📄 AI Software Documentation Generator")

    project_name = st.text_input(
        "Project Name",
        key="doc_project"
    )

    description = st.text_area(
        "Project Description",
        height=180,
        placeholder=(
            "Describe the project purpose, users, features, "
            "and technologies."
        ),
        key="doc_description"
    )

    document_type = st.selectbox(
        "Select Document Type",
        [
            "Software Requirements Specification (SRS)",
            "User Stories",
            "Technical Documentation",
            "Software Design Document",
            "Project Overview"
        ]
    )

    if st.button(
        "Generate Documentation",
        type="primary",
        key="generate_documentation"
    ):

        if not project_name.strip() or not description.strip():
            st.warning(
                "Please enter the project name and description."
            )

        else:

            prompt = f"""
Generate a professional {document_type}.

PROJECT NAME:
{project_name}

PROJECT DESCRIPTION:
{description}

For an SRS, include:
- Introduction and purpose
- Scope
- Functional requirements
- Non-functional requirements
- External interfaces
- Constraints and assumptions
- Acceptance criteria

For User Stories, include:
- User roles
- User stories in the format:
  As a [user], I want [feature], so that [benefit].
- Priority
- Acceptance criteria

For Technical Documentation, include:
- System overview
- Architecture
- Modules
- Data flow
- Database design where relevant
- APIs where relevant
- Security
- Installation and usage

For other document types, use suitable professional sections.

Clearly label assumptions and missing details.
Use headings, numbered lists, and Markdown formatting.
"""

            try:
                with st.spinner("Generating documentation..."):

                    result = ask_groq(
                        prompt,
                        "You are a professional software documentation engineer."
                    )

                show_result(
                    result,
                    "software_documentation.md"
                )

            except Exception as e:
                st.error(f"Error: {e}")


# ==================================================
# 10. TEST CASE GENERATOR AND BUG DETECTOR
# ==================================================

elif tool == "🧪 Test Case Generator & Bug Detector":

    st.header("🧪 AI Test Case Generator & Bug Detector")

    st.write(
        "Submit Python code to identify potential bugs "
        "or generate unit tests."
    )

    code = st.text_area(
        "Paste Your Python Source Code",
        height=300,
        placeholder=(
            "def divide(a, b):\n"
            "    return a / b"
        ),
        key="testing_code"
    )

    operation = st.radio(
        "Choose Operation",
        [
            "Detect Bugs",
            "Generate Unit Tests",
            "Both"
        ],
        horizontal=True
    )

    if st.button(
        "Run Code Analysis",
        type="primary",
        key="run_analysis"
    ):

        if not code.strip():
            st.warning("Please paste your Python source code.")

        else:

            if operation == "Detect Bugs":

                prompt = f"""
Review this Python code for potential bugs.

CODE:
```python
{code}
```

Report:
1. Program summary
2. Syntax issues visible from the source
3. Potential runtime errors
4. Logical bugs
5. Boundary and edge cases
6. Potential security issues
7. Recommended fixes
8. Corrected code where appropriate

Distinguish confirmed issues from possible risks.
Do not claim that you executed the code.
Use Markdown.
"""

            elif operation == "Generate Unit Tests":

                prompt = f"""
Generate Python unit test cases for the following code.

CODE:
```python
{code}
```

Use the built-in unittest framework.

Include:
1. Tests for normal cases
2. Boundary and edge cases
3. Invalid inputs where appropriate
4. Expected exceptions where appropriate
5. Clear test method names
6. Instructions for running the tests

Do not modify the original source code.
State any assumptions about its interface.
Do not claim the tests have been executed.
Format the response in Markdown.
"""

            else:

                prompt = f"""
Analyze the Python code and generate both a bug report
and unit test cases.

CODE:
```python
{code}
```

SECTION A: BUG REPORT
- Program summary
- Potential runtime and logical bugs
- Edge cases
- Recommended fixes

SECTION B: UNIT TESTS
- Use Python's unittest framework.
- Include normal, boundary, and invalid-input cases.
- Include expected exceptions where appropriate.
- Explain how to run the tests.

Clearly distinguish confirmed issues from possible issues.
Do not claim that you executed the code.
Use Markdown.
"""

            try:
                with st.spinner(
                    "Analyzing code and preparing results..."
                ):

                    result = ask_groq(
                        prompt,
                        "You are a senior Python testing and code review expert."
                    )

                show_result(
                    result,
                    "code_review_and_tests.md"
                )

            except Exception as e:
                st.error(f"Error: {e}")


# ==================================================
# 11. FOOTER
# ==================================================

st.divider()

st.caption(
    "AI Software Engineering Assistant | "
    "Python + Streamlit + Groq API | "
    f"Session date: {datetime.now().strftime('%d-%m-%Y')}"
)
