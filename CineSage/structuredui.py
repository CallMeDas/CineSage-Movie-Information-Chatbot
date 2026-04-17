import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

# Load env
load_dotenv()

# Pydantic Model
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    directory: Optional[str]   # (keeping as your original)
    cast: List[str]
    ratings: Optional[float]
    summary: str

# Parser
parser = PydanticOutputParser(pydantic_object=Movie)

# Model
model = ChatMistralAI(model="mistral-large-latest")

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
Extract movie information from the paragraph.

{format_instructions}
"""),
    ("human", "{paragraph}")
])

# UI
st.title("Movie Info Extractor")

user_input = st.text_area("Enter movie paragraph")

if st.button("Extract"):
    if user_input.strip() == "":
        st.warning("Please enter a paragraph")
    else:
        final_prompt = prompt.format_messages(
            paragraph=user_input,
            format_instructions=parser.get_format_instructions()
        )

        response = model.invoke(final_prompt)

        st.text_area("Output", response.content, height=300)