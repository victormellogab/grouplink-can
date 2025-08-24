from gerar_relatorios import gerar_relatorio
from baixar_relatorio import baixar_relatorio
from relatorio_completo import gerar_payload

if __name__ == "__main__":
    # Pasta onde os relatórios gerados serão salvos
    pasta_destino = r"C:\relatorios-grouplink\nao-excluir"

    # Cria o payload com os parâmetros do relatório
    payload = gerar_payload()
    report_name = payload["name"]

    print(f"\n=== Gerando {report_name} ===")
    try:
        # Envia requisição POST para gerar o relatório na API
        report_id, report_name = gerar_relatorio(payload)

        # Baixa o relatório já gerado e salva em CSV local
        baixar_relatorio(
            destino_csv=f"{pasta_destino}\\{report_name}.csv",
            wait_time=30  # --> Tempo de espera para o relatório ficar pronto
        )
    except Exception as e:
        # Captura e exibe erros que ocorrerem durante geração ou download
        print(f"Erro no relatório {report_name}: {e}")
 