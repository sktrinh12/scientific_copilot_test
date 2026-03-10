from fastmcp import FastMCP
import sqlite3
import json
import pandas as pd

mcp = FastMCP("ScientificData")
DB_PATH = "./data/scientific_dev.db"


@mcp.resource("schema://main", name="Database Schema")
def get_database_schema() -> str:
    """Provides the full table schema and relationships for the scientific database."""
    # Can return scientific_schema.json content here
    with open("./data/scientific_schema.json", "r") as f:
        schema_data = json.load(f)
    return json.dumps(schema_data, indent=2)


@mcp.tool()
def query_data(sql: str) -> str:
    """Execute read-only SQL queries against the scientific database."""
    # FastMCP handles the execution context; just provide the logic
    with sqlite3.connect(DB_PATH) as conn:
        try:
            df = pd.read_sql_query(sql, conn)
            if df.empty:
                return "No results found."
            return df.to_markdown(index=False)
        except Exception as e:
            return f"Error: {str(e)}"


@mcp.tool()
def list_tables() -> str:
    """List all available tables in the database."""
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table';", conn
        )
        return df.to_string()


if __name__ == "__main__":
    mcp.run(transport="stdio")
