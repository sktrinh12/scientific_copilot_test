import json
from langchain.tools import tool
from db_client import run_query
from schema_context import JOIN_MAP

with open(".data/scientific_schema.json") as f:
    SCHEMA = json.load(f)


@tool
def list_datasets():
    """Return all scientific datasets"""
    return list(SCHEMA.keys())


@tool
def describe_dataset(dataset: str):
    """Return the column definitions and metadata for a specific dataset."""
    if dataset not in SCHEMA:
        return "Dataset not found"

    return SCHEMA[dataset]["columns"]


@tool
def dataset_relationships():
    """Return relationships between datasets"""
    return SCHEMA["relationships"]


@tool
def query_scientific_data(sql: str):
    """Execute SQL against Athena database"""
    print(f"--- EXECUTING SQL: {sql} ---")
    if "delete" in sql.lower():
        return "Unsafe query rejected"

    if "limit" not in sql.lower():
        sql += " LIMIT 50"

    return run_query(sql).to_string()


@tool
def get_join_paths(table_name: str):
    """Return tables that can be joined with the provided table and the join conditions."""
    if table_name not in JOIN_MAP:
        return "No join paths found."
    return JOIN_MAP[table_name]
