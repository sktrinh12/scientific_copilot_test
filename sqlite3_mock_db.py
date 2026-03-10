import sqlite3
import pandas as pd
from config import DB_FILE

conn = sqlite3.connect(DB_FILE)

pd.read_csv(
    "client_preludetx_tecan_parser_v1_root.csv",
).to_sql(
    "client_preludetx_tecan_parser_v1_root",
    conn,
    if_exists="replace",
    index=False,
)

pd.read_csv(
    "client_preludetx_tecan_parser_v1_plates.csv",
).to_sql(
    "client_preludetx_tecan_parser_v1_plates",
    conn,
    if_exists="replace",
    index=False,
)

pd.read_csv(
    "client_preludetx_tecan_parser_v1_fluids.csv",
).to_sql(
    "client_preludetx_tecan_parser_v1_fluids",
    conn,
    if_exists="replace",
    index=False,
)

pd.read_csv(
    "client_preludetx_tecan_parser_v1_tecan_file_data.csv",
).to_sql(
    "client_preludetx_tecan_parser_v1_tecan_file_data",
    conn,
    if_exists="replace",
    index=False,
)

pd.read_csv(
    "client_preludetx_tecan_parser_v1_tecan_file_data_wells.csv",
).to_sql(
    "client_preludetx_tecan_parser_v1_tecan_file_data_wells",
    conn,
    if_exists="replace",
    index=False,
)
