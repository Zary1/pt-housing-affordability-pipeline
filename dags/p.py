import json

with open ("../data/bronze/ine_0012653_2021.json", encoding="utf-8") as f:
    d= json.load(f)[0]


print("Sucesso:", d.get("Sucesso"))
dados=d["Dados"]

if isinstance(dados,dict):
    print("Chaves (períodos):", list(dados.keys()))
    primeira=list(dados.keys())[0]
    print (f"\nPrimeiros 3 registos de {primeira}:")

    for reg in dados[primeira][:3]:
        print(reg)