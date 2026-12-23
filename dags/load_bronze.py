import json
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine,text
from sqlalchemy.engine import URL

load_dotenv()

BRONZE_DIR = Path(__file__).resolve().parent.parent / "data" / "bronze"


def get_engine():
    url = URL.create(
        "mssql+pyodbc",
        username="sa",
        password=os.getenv("MSSQL_SA_PASSWORD"),
        host=os.getenv("MSSQL_HOST", "localhost"),
        port=1433,
        database="rent_burden",
        query={
            "driver": "ODBC Driver 17 for SQL Server",
            "TrustServerCertificate": "yes",
        },
    )
    return create_engine(url)


def flatten_bronze(pasta=BRONZE_DIR):
    linhas = []
    for ficheiro in sorted(Path(pasta).glob("ine_*.json")):
        _, varcd, ano = ficheiro.stem.split("_")

        with open(ficheiro, encoding="utf-8") as f:
            d = json.load(f)[0]

        for r in d["Dados"][ano]:
            linhas.append({
                "varcd": varcd,
                "ano": int(ano),
                "geocod": r["geocod"],
                "geodsg": r["geodsg"],
                "valor": r.get("valor"),
                "sinal_conv": r.get("sinal_conv"),
            })
    return linhas

def load_bronze(engine,linhas):
    df=pd.DataFrame(linhas)
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE bronze.ine_raw"))
        df.to_sql("ine_raw",conn ,schema="bronze",if_exists="append",index=False)


"Add bronze load: flatten INE JSON and load into SQL Server"
if __name__ == "__main__":
    engine=get_engine()
    linhas = flatten_bronze()
    print("Total de linhas:", len(linhas))

    load_bronze(engine,linhas)

    with engine.connect() as conn:
        n=conn.execute(text("select count(*) from bronze.ine_raw")).scalar()
    print("Linhas na tabela: ", n)
 