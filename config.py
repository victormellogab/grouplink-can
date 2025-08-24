import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

# Obtém a chave de autenticação Bearer do .env
BEARER_KEY = os.getenv("TOKEN_BEARER")

# URL base da API para requisições de relatórios
BASE_URL = "https://grouplink-api.grouplinkone.com/reports?name="

# Cabeçalhos HTTP padrão para autenticação e tipo de conteúdo JSON
HEADERS = {
    "Authorization": BEARER_KEY,
    "Content-Type": "application/json"
}
 