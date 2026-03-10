import json
from db_client import run_query
from config import ATHENA_DB
from tables_subset import table_names



def get_tables():
    query = """
    SELECT name
    FROM sqlite_master
    WHERE type='table'
    """

    df = run_query(query)

    return df["name"].tolist()


# def get_tables():
#     q = f"""
#     SELECT table_name
#     FROM information_schema.tables
#     WHERE table_schema = '{DB}'
#     """
#
#     df = run_query(q)
#     return df["table_name"].tolist()


def get_columns(table):
    query = f"PRAGMA table_info({table});"

    df = run_query(query)
    print(df)
    cols = []

    for _, row in df.iterrows():
        cols.append({"column_name": row["name"], "data_type": row["type"]})

    return cols


# def get_columns(table):
#
#     q = f"""
#     SELECT column_name, data_type
#     FROM information_schema.columns
#     WHERE table_schema = '{DB}'
#     AND table_name = '{table}'
#     """
#
#     return run_query(q).to_dict(orient="records")

def infer_relationships(tables):

    relationships = []

    for t in tables:

        if t.endswith("_wells"):
            parent = t.replace("_wells", "")
            relationships.append((t, parent))

        if t.endswith("_data"):
            parent = t.replace("_data", "_root")
            relationships.append((t, parent))

    return relationships


def build_schema():

    tables = get_tables()

    schema = {}

    for t in tables:

        schema[t] = {
            "columns": get_columns(t)
        }

    schema["relationships"] = infer_relationships(tables)

    with open("./data/scientific_schema.json", "w") as f:
        json.dump(schema, f, indent=2)

    return schema


if __name__ == "__main__":
    build_schema()
