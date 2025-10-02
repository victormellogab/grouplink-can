import os
from dotenv import load_dotenv
import sys

# Pega o diretório do .exe ou do script
if getattr(sys, 'frozen', False):  # está rodando como .exe
    BASE_DIR = os.path.dirname(sys.executable)
else:  # rodando como script Python
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Carrega o .env a partir do mesmo diretório do exe/script
load_dotenv(os.path.join(BASE_DIR, ".env"))

# Pega a chave de autenticação
BEARER_KEY = os.getenv("TOKEN_BEARER")

BASE_URL = "https://grouplink-api.grouplinkone.com/reports?name="

HEADERS = {
    "Authorization": BEARER_KEY,
    "Content-Type": "application/json"
}
