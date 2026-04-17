from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatMistralAI(model="mistral-large-latest")

prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a professional Movie Information Extraction Assistant.
Your task:
Extract useful structured information from the movie paragraph.

Rules:
- Output ONLY plain text
- NO markdown (no ###, no **, no ---)
- NO extra explanation
- NO repetition
- FOLLOW the exact format below
- If information is missing, write NULL
- Keep plot very short (2–3 lines max)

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
"""),

    ("human", """
Extract information from this paragraph:
{paragraph}
""")
])

para = input('Enter your paragraph')

final_prompt = prompt.format_messages(
    paragraph=para
)

movie = '''Interstellar (2014) is a critically acclaimed sci-fi epic directed by Christopher Nolan, starring Matthew McConaughey and Anne Hathaway. It follows astronauts traveling through a wormhole to find a new home for humanity as Earth dies. The film is celebrated for its visuals, Hans Zimmer score, and scientific accuracy regarding gravity and time dilation.'''
response = model.invoke(movie +'can you extract the summary and information of the movie. give in short structured format')

print(response.content)