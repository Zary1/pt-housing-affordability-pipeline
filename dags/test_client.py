from ine_client import session

r = session.get(
    "https://www.ine.pt/ine/json_indicador/pindicaMeta.jsp",
    params={"varcd": "0014698", "lang": "PT"},
    timeout=(45, 120),
)
print(r.status_code, len(r.content), "bytes")