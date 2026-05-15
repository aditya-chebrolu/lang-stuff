from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import Optional

load_dotenv()

# .with_structured_output() is the modern shorthand — no manual parser or
# format instructions needed. The SDK handles the schema binding internally
# (uses tool/function calling under the hood when available).

class MovieReview(BaseModel):
    title: str = Field(description="Movie title")
    sentiment: str = Field(description="Overall sentiment: positive, negative, or mixed")
    score: int = Field(description="Score out of 10")
    summary: str = Field(description="One-sentence summary of the review")
    recommended: bool = Field(description="Whether the reviewer recommends the movie")
    genre: Optional[str] = Field(default=None, description="Primary genre if mentioned")

llm = ChatOpenAI(model="gpt-4o-mini")
structured_llm = llm.with_structured_output(MovieReview)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a movie review analyser. Extract structured data from the review."),
        ("human", "{review}"),
    ]
)

chain = prompt | structured_llm

result = chain.invoke(
    {
        "review": (
            "Dune Part Two was absolutely stunning. The visuals were breathtaking "
            "and the performances were top-notch. I'd give it a 9/10 — a must-watch "
            "for any sci-fi fan. Villeneuve has outdone himself."
        )
    }
)
print(result)
print(f"Recommended: {result.recommended}, Score: {result.score}/10")
