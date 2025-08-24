import requests
from config import BASE_URL, HEADERS

def gerar_relatorio(payload):
    # Cria relatório no sistema (não retorna URL de download)
    resp = requests.post(f"{BASE_URL}/reports", json=payload, headers=HEADERS)
    resp.raise_for_status()
    report_id = resp.json()["id"]
    report_name = payload["name"]
    print(f"Relatório solicitado. ID: {report_id}, Nome: {report_name}")
    
    # Apenas retorna o id ou nome
    return report_id, report_name
 