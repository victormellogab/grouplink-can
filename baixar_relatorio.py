import os
import time
import requests
import zipfile
import io
from salvar_csv import salvar_csv_novo
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# Obtém o ID da organização a partir do .env
ORG_ID = os.getenv("ORG_ID")

def baixar_relatorio(destino_csv, wait_time=30):
    # URL fixa do relatório zipado (com assinatura e credenciais temporárias)
    download_url = f"https://gl-uploads-oo-prod.nyc3.digitaloceanspaces.com/gl-uploads-oo-prod/jobs/org-id{ORG_ID}/384000/output.zip?response-content-disposition=attachment%3B%20filename%3D%22hhh.zip%22&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=DO801RLNQKGV6UM4A62V%2F20250822%2Fnyc3%2Fs3%2Faws4_request&X-Amz-Date=20250822T155449Z&X-Amz-Expires=300000&X-Amz-SignedHeaders=host&X-Amz-Signature=9ed1a78eb9c623368773063610999dbd4ebb1afaa7ff25d3390244e8860c5e2b"

    # Garante que a pasta de destino existe
    os.makedirs(os.path.dirname(destino_csv), exist_ok=True)

    # Espera um tempo para o relatório ser gerado antes de baixar
    print(f"⏳ Aguardando {wait_time}s para o relatório ficar pronto...")
    time.sleep(wait_time)

    # Faz o download do arquivo zip do relatório
    print("➡️ Iniciando download...")
    r = requests.get(download_url, stream=True)
    r.raise_for_status()  # --> Interrompe caso ocorra erro no download

    # Abre o zip em memória
    with zipfile.ZipFile(io.BytesIO(r.content)) as zip_ref:
        nome_arquivo = zip_ref.namelist()[0]  # --> Pega o nome do CSV dentro do zip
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
 