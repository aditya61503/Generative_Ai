from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel
from typing import List, Optional
load_dotenv()

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(model='mistral-small-latest')

class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    main_cast: Optional[List[str]]
    rating: Optional[float]
    summary: Optional[str]

parser = PydanticOutputParser(pydantic_object=Movie)

extraction_prompt = PromptTemplate.from_template("""
You are an expert information extractor.
Extract movie information from the paragraph below.

{format_instructions}

Paragraph:
{paragraph}
""")

chain = extraction_prompt | model | parser

paragraph = input("Paste your paragraph:\n> ")
response = chain.invoke({
    "paragraph": paragraph,
    "format_instructions": parser.get_format_instructions()
})

print("\n────────────────────────────────────────")
print("         EXTRACTED INFORMATION")
print("────────────────────────────────────────")
print(response)
print("────────────────────────────────────────")