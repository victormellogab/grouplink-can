## ⚙️ Como Usar o Script

Configurar .env com suas credenciais:

- TOKEN_BEARER=
- ORG_ID=

> Solicitar o arquivo .env para execução do script no e-mail: victor.mello@grupoaguasdobrasil.com.br.
> Sem ele, o código não funciona!


## ⬇️ Instalar dependências:

```bash
pip install -r requirements.txt
```

Executar automação:
```bash
python main.py
```

Saída esperada:
```text
C:\relatorios-grouplink\nao-excluir
```


## 🌐 Funcionamento do Script

### 1. Envia uma requisição para gerar o relatório
O endpoint principal para criação de relatórios é:

```http
POST https://grouplink-api.grouplinkone.com/reports
```

- Exemplo de payload:
```bash
{
  "name": "relatorio_completo_leituras",
  "type": "EventListRange",
  "params": {
    "from": "2025-08-09T00:00:00Z",
    "until": "2025-08-23T23:59:59Z",
    "group_ids": []
  }
}
```

Com isso, o código então envia essa requisição para criar o relatório no servidor. 


### 2. Download automático do relatório
Agora que o relatório já foi criado, o código faz uma requisição GET no link:
```bash
https://gl-uploads-oo-prod.nyc3.digitaloceanspaces.com/gl-uploads-oo-prod/jobs/org-id{ORG_ID}/384000/output.zip?response-content-disposition=attachment%3B%20filename%3D%22hhh.zip%22&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Credential=DO801RLNQKGV6UM4A62V%2F20250822%2Fnyc3%2Fs3%2Faws4_request&X-Amz-Date=20250822T155449Z&X-Amz-Expires=300000&X-Amz-SignedHeaders=host&X-Amz-Signature=9ed1a78eb9c623368773063610999dbd4ebb1afaa7ff25d3390244e8860c5e2b
```

Com isso:
- O código faz um requests no link
- Baixa o relatório
- Normaliza os dados
- Salva em **CSV** em uma pasta específica


## 🔍 Como descobrir o fluxo da API

Para chegar na automação, é necessário inspecionar as chamadas da aplicação web no navegador:

1. **Abrir DevTools**
   - Aperte `F12` no navegador.
   - Vá até a aba **Network**.
   - Filtros: selecione **XHR / Fetch** para visualizar apenas chamadas AJAX.

2. **Gerando manualmente um relatório**
   - Na interface da Grouplink, solicite um relatório.
   - O navegador registra um `POST` para o endpoint:
     ```
     https://grouplink-api.grouplinkone.com/reports
     ```
   - Esse `POST` contém no **payload** (body) um JSON com:
     - `name`: nome do relatório
     - `type`: tipo do relatório
     - `params`: filtros de data, grupo, etc.

   Exemplo capturado:
   ```json
   {
     "name": "relatorio_completo_leituras",
     "type": "EventListRange",
     "params": {
       "from": "2025-08-09T00:00:00Z",
       "until": "2025-08-23T23:59:59Z",
       "group_ids": []
     }
   }


3. **Identificando o download**

Após a criação do relatório, ainda no Network, observamos que a aplicação fazia uma chamada GET para uma URL de download em digitaloceanspaces:
```bash
https://gl-uploads-oo-prod.nyc3.digitaloceanspaces.com/gl-uploads-oo-prod/jobs/org-idXXXX/384000/output.zip?...assinatura...
```

Essa URL contém credenciais temporárias (query string assinada), ou seja, ela já vem pronta para o download.

- Confirmando no JSON
- Em algumas respostas da API (ou no reports?name=...) é possível encontrar metadados que confirmam a existência do relatório recém-gerado.
- Mas na prática, o navegador já usava diretamente o link assinado para baixar o ZIP.

📌 Resumindo:

- O POST /reports inicia a criação.
- A aplicação web automaticamente dispara o GET para o ZIP assinado.
- O script replica exatamente esse fluxo, mas de forma automatizada (primeiro cria, depois baixa o arquivo).


## 🛠️ Tecnologias Utilizadas

- Python 3.10+ → Linguagem principal.
- Requests → Consumo de APIs HTTP.
- Pandas → Manipulação e análise de CSVs.
- python-dotenv → Gerenciamento de variáveis de ambiente.


## 🔮 Possíveis Expansões

- Suporte para múltiplos relatórios além de relatorio_completo_leituras.
- Integração com agendamento via cron (Linux) ou Task Scheduler (Windows).
- Exportação automática para banco de dados (PostgreSQL, BigQuery, etc).
- Monitoramento e alertas em caso de falha de geração/download.
- Adicionar logging para monitorar o processo.
