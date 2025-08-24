def normalizar_csv(arquivo, separador_alvo=";"):
    # Abre o CSV original e lê todo o conteúdo em UTF-8
    with open(arquivo, "r", encoding="utf-8") as f:
        conteudo = f.read()

    # Pega a primeira linha para detectar o separador usado
    primeira_linha = conteudo.splitlines()[0]

    # Se estiver usando vírgula como separador e não houver ponto-e-vírgula, substitui vírgula pelo separador alvo (padrão ";")
    if "," in primeira_linha and ";" not in primeira_linha:
        conteudo = conteudo.replace(",", separador_alvo)

    # Escreve o conteúdo de volta no arquivo, já normalizado
    with open(arquivo, "w", encoding="utf-8") as f:
        f.write(conteudo)

    # Indica que o CSV foi normalizado com sucesso
    print(f"✅ CSV normalizado: {arquivo}")
 