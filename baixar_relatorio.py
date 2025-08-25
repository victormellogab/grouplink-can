import os
import time
import requests
import zipfile
import io
from salvar_csv import salvar_csv_novo
from dotenv import load_dotenv
from config import BASE_URL, HEADERS

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

def obter_ultimo_relatorio(report_name):
    # Consulta a API e retorna o relatório mais recente com status 'completed'.
    resp = requests.get(f"{BASE_URL}{report_name}", headers=HEADERS)
    resp.raise_for_status()
    dados = resp.json()

    # Filtra só relatórios completos
    relatorios = [r for r in dados["rows"] if r["status"] == "completed"]
    if not relatorios:
        raise RuntimeError("Nenhum relatório disponível com status 'completed'.")

    # Ordena por data de criação e pega o último
    relatorios.sort(key=lambda r: r["created_at"], reverse=True)
    return relatorios[0]  # O mais recente


def baixar_relatorio(report_name, destino_csv, wait_time=30):
    # Baixa o relatório mais recente disponível e salva no destino.
    print(f"⏳ Aguardando {wait_time}s para o relatório ser gerado...")
    time.sleep(wait_time)

    # Busca o último relatório
    relatorio = obter_ultimo_relatorio(report_name)
    download_url = relatorio["download_url"]

    print(f"➡️ Baixando relatório: {relatorio['name']} (ID {relatorio['id']})")

    # Faz download
    r = requests.get(download_url, stream=True)
    r.raise_for_status()

    # Garante pasta destino
    os.makedirs(os.path.dirname(destino_csv), exist_ok=True)

    # Extrai o CSV do ZIP em memória
    with zipfile.ZipFile(io.BytesIO(r.content)) as zip_ref:
        nome_arquivo = zip_ref.namelist()[0]
        caminho_tmp = os.path.join(os.path.dirname(destino_csv), "tmp_relatorio.csv")

        # Extrai o CSV temporário para o disco
        with zip_ref.open(nome_arquivo) as csv_file, open(caminho_tmp, "wb") as f_out:
            f_out.write(csv_file.read())

    # Processa o CSV com a função robusta que detecta encoding e separador, e atualiza o destino final
    salvar_csv_novo(caminho_tmp, destino_csv)

    # Remove arquivo temporário
    os.remove(caminho_tmp)

    # Indica que o CSV foi atualizado com sucesso
    print(f"📄 CSV atualizado em: {destino_csv}")
