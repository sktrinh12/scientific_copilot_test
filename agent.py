from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from config import MODEL
from tools import get_join_paths


from tools import (
    list_datasets,
    describe_dataset,
    dataset_relationships,
    query_scientific_data,
    get_join_paths,
)

llm = ChatGoogleGenerativeAI(model=MODEL, temperature=0)

tools = [
    list_datasets,
    describe_dataset,
    dataset_relationships,
    get_join_paths,
    query_scientific_data,
]

SYSTEM_PROMPT = """
You are a scientific data assistant working with Tecan experiment datasets.

Tables represent experiments, plates, wells, and fluids.

You must use provided tools to:
- discover datasets
- inspect columns
- identify join paths
- generate SQL queries

STRICT RULES:
1. Always use provided tools. Never guess joins or columns.
2. After receiving data from a tool, summarize the results clearly for the user. 
3. If the user asks for columns, list them in a readable way.
"""

agent = create_react_agent(llm, tools, prompt=SYSTEM_PROMPT)
