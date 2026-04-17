import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

# Load env
load_dotenv()

# Model
model = ChatMistralAI(model="mistral-large-latest")

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a professional Movie Information Extraction Assistant.
Your task:
Extract useful structured information from the movie paragraph.

STRICT INSTRUCTIONS:
- Output ONLY plain text
- NO markdown
- NO extra explanation
- NO repetition
- FOLLOW the exact format below
- DO NOT skip any field
- If information is missing, write NULL
- Keep plot very short (2–3 lines max)
- Short Summary is MANDATORY

Output Format:
- Movie Title:
- Release Year:
- Genre:
- Director:
- Main Cast:
- Setting/ Location:
- Plot:
- Themes:
- Ratings:
- Notable Features:

Short Summary:
     Summary here.
"""),

    ("human", """
Extract information from this paragraph:
{paragraph}
""")
])

# UI
st.title("Movie Info Extractor")

user_input = st.text_area("Enter movie paragraph")

if st.button("Extract"):
    if user_input.strip() == "":
        st.warning("Please enter a paragraph")
    else:
        final_prompt = prompt.format_messages(
            paragraph=user_input
        )

        response = model.invoke(final_prompt)

        st.text_area("Output", response.content, height=300)