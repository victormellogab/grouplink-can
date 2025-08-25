from gerar_relatorios import gerar_relatorio
from baixar_relatorio import baixar_relatorio
from relatorio_completo import gerar_payload

if __name__ == "__main__":
    # Pasta onde os relatórios gerados serão salvos
    pasta_destino = r"C:\relatorios-grouplink\nao-excluir"

    # 1. Cria o payload com os parâmetros do relatório
    payload = gerar_payload()
    report_name = payload["name"]

    print(f"\n=== Gerando {report_name} ===")
    try:
        # 2. Solicita à API a criação do relatório (POST /reports)
        report_id, report_name = gerar_relatorio(payload)

        # 3. Baixa o relatório mais recente (buscando a URL correta via GET /reports?name=...)
        baixar_relatorio(
            report_name=report_name,  # <- novo parâmetro!
            destino_csv=f"{pasta_destino}\\{report_name}.csv",
            wait_time=30
        )
    except Exception as e:
        # Captura e exibe erros que ocorrerem durante geração ou download
        print(f"Erro no relatório {report_name}: {e}")
 