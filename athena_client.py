import boto3
import time
import pandas as pd
from config import AWS_REGION, ATHENA_DB

athena = boto3.client("athena", region_name=AWS_REGION)


def run_query(query):

    response = athena.start_query_execution(
        QueryString=query,
        QueryExecutionContext={"Database": ATHENA_DB},
    )

    query_execution_id = response["QueryExecutionId"]

    while True:

        result = athena.get_query_execution(
            QueryExecutionId=query_execution_id
        )

        state = result["QueryExecution"]["Status"]["State"]

        if state in ["SUCCEEDED", "FAILED", "CANCELLED"]:
            break

        time.sleep(2)

    if state != "SUCCEEDED":
        raise Exception("Athena query failed")

    results = athena.get_query_results(
        QueryExecutionId=query_execution_id
    )

    rows = []
    columns = []

    for i, row in enumerate(results["ResultSet"]["Rows"]):

        data = [col.get("VarCharValue", None) for col in row["Data"]]

        if i == 0:
            columns = data
        else:
            rows.append(data)

    df = pd.DataFrame(rows, columns=columns)

    return df
