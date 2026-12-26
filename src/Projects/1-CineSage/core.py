from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate    # importing prompt templates



# model = ChatGroq(model="openai/gpt-oss-120b")
# propmt = ChatPromptTemplate.from_template(
#     """
#     ('system', 


#     """
# )            # creating template




from pydantic import BaseModel                           # create schema base-model
from typing import List, Optional                        # to create optional params within schema
from langchain_core.output_parsers import PydanticOutputParser      # to create a parser

# SCHEMA
class Movie(BaseModel):
    title : str
    release_year : Optional[int]
    director : Optional[str]
    rating : Optional[float]
    cast : List[str]
    genre : Optional[List[str]]
    summary : str


# PARSER

parser = PydanticOutputParser(pydantic_object=Movie)


# MODEL

model = ChatGroq(model="openai/gpt-oss-120b")
propmt = ChatPromptTemplate.from_messages([
    ('system',"""
        Extract movie information from the paragraph
        {format_instructions}
    """),
    ("human","{paragraph}")
])

para = input("Give your paragraph: ")
final_prompt = propmt.invoke(
    {
    "paragraph" : para,
    'format_instructions' : parser.get_format_instructions()
})

# Extracting info
response = model.invoke(final_prompt)
movie_data = parser.parse(response.content)

print(movie_data)