import json
import os
from pathlib import Path
from ine_client import session

URL = "https://www.ine.pt/ine/json_indicador/pindica.jsp"
Bronze_dir = Path(__file__).resolve().parent.parent / "data" / "bronze"

Indicadores= {
  "0014698": {"anos": [2020, 2021, 2022, 2023, 2024, 2025], "filtros": {}},
   "0012653": {"anos": [2021, 2022, 2023, 2024], "filtros": {"Dim3": "T"}},  
}

def extract_all():
    #Bronze_dir.mkdir(parents=True,exist_ok=True)

    for varcd, config in Indicadores.items():
        for ano in config["anos"]:
            params={"op": 2, "varcd": varcd, "Dim1": f"S7A{ano}", "lang": "PT"}
            params.update(config["filtros"])

            r=session.get(URL,params=params,timeout=(45,120))
            r.raise_for_status()
            d=r.json()[0]

            if "Verdadeiro" not in d.get("Sucesso",{}): 
                raise RuntimeError(f"INE devolveu rerro em {varcdc}{ano}:{d.get('Sucesoo')}")

            with open(Bronze_dir / f"ine_{varcd}_{ano}.json", "w",encoding="utf-8") as f:
                json.dump([d],f,ensure_ascii=False)

                print(varcd,ano,"ok")


if __name__ == "__main__":
    extract_all()


