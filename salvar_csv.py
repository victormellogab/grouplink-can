import os
import csv
import pandas as pd

# Colunas que definem unicidade; None = todas as colunas
CHAVES_UNICAS = None  # ex.: ["id"]

def detectar_formato_csv(caminho, fallback_sep=",", fallback_encoding="utf-8"):
    # Detecta encoding e delimitador de CSV usando amostra do arquivo
    encodings_tentar = ["utf-8-sig", "utf-8", "latin1"]
    sample = None
    for enc in encodings_tentar:
        try:
            # Lê uma amostra do arquivo
            with open(caminho, "r", encoding=enc, errors="strict", newline="") as f:
                sample = f.read(200_000)  # 200 KB
            if sample:
                # Tenta detectar delimitador
                try:
                    dialect = csv.Sniffer().sniff(sample, delimiters=[",",";","|","\t"])
                    sep = dialect.delimiter
                except Exception:
                    sep = fallback_sep
                return enc, sep
        except Exception:
            continue
    # Fallback genérico caso não detecte
    return fallback_encoding, fallback_sep

def ler_df(caminho, enc=None, sep=None):
    # Lê CSV para DataFrame de forma robusta, detectando formato se necessário
    if enc is None or sep is None:
        enc_d, sep_d = detectar_formato_csv(caminho)
        enc = enc or enc_d
        sep = sep or sep_d

    # Engine='python' lida melhor com linhas/aspas problemáticas
    df = pd.read_csv(
        caminho,
        encoding=enc,
        sep=sep,
        engine="python",
        dtype=str,
        na_filter=False
    )
    return df, enc, sep

def salvar_csv_novo(csv_novo_path, csv_destino):
    # Detecta formato do CSV novo
    enc_novo, sep_novo = detectar_formato_csv(csv_novo_path)

    if os.path.exists(csv_destino):
        # Mantém formato do arquivo de destino se já existir
        enc_dest, sep_dest = detectar_formato_csv(csv_destino)
        enc_out, sep_out = enc_dest, sep_dest

        # Lê dados existentes e novos
        df_existente, _, _ = ler_df(csv_destino, enc_dest, sep_dest)
        df_novo, _, _ = ler_df(csv_novo_path, enc_novo, sep_novo)

        # Alinha colunas (inclui novas colunas do CSV novo)
        todas_cols = list(dict.fromkeys(list(df_existente.columns) + list(df_novo.columns)))
        df_existente = df_existente.reindex(columns=todas_cols, fill_value="")
        df_novo = df_novo.reindex(columns=todas_cols, fill_value="")

        # Concatena arquivos existentes e novos
        df_final = pd.concat([df_existente, df_novo], ignore_index=True)

    else:
        # Destino não existe — usa o formato do novo CSV
        df_final, enc_out, sep_out = ler_df(csv_novo_path, enc_novo, sep_novo)

    # Remove duplicados usando chaves definidas ou todas as colunas
    if CHAVES_UNICAS:
        df_final = df_final.drop_duplicates(subset=CHAVES_UNICAS, keep="last")
    else:
        df_final = df_final.drop_duplicates(keep="last")
    
    # Salva CSV final mantendo separador e encoding
    df_final.to_csv(csv_destino, index=False, encoding=enc_out, sep=sep_out)

    # Imprime resumo da operação
    print(
        f"✅ Merge concluído: {len(df_final)} linhas "
        f"(sep='{sep_out}', enc='{enc_out}')"
    )
 