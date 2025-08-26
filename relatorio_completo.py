from datetime import datetime, timedelta

def gerar_datas_automaticas():
    # Momento atual em UTC
    agora = datetime.utcnow()

    # Calcula o início do período como 15 dias atrás à meia-noite
    data_from = (agora - timedelta(days=15)).replace(hour=0, minute=0, second=0, microsecond=0)

    # "Until" é o instante atual
    data_until = agora

    # Converte para ISO 8601 com sufixo Z (UTC)
    from_iso = data_from.isoformat() + "Z"
    until_iso = data_until.isoformat() + "Z"

    return from_iso, until_iso

def gerar_payload():
    # Gera o intervalo de datas automaticamente
    from_iso, until_iso = gerar_datas_automaticas()

    # Constrói o payload para a API usando o intervalo de datas
    return {
        "name": "relatorio_completo_leituras",
        "type": "EventListRange",
        "params": {
            "from": from_iso,
            "until": until_iso,
            "group_ids": []
        }
    }
