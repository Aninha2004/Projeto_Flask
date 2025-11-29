# Importa o módulo 'os', que permite acessar variáveis de ambiente do sistema
import os 

# Importa função para carregar variáveis do arquivo .env
from dotenv import load_dotenv

# Carrega automaticamente as variáveis definidas no arquivo .env
# Exemplo: SECRET_KEY, DATABASE_URL, etc.
load_dotenv()


class Config:
    """
    Classe que armazena as configurações da aplicação.
    O Flask usa essa classe para configurar banco de dados,
    chave secreta, e outros parâmetros essenciais.
    """

    # Chave secreta usada pelo Flask para sessões, cookies seguros e CSRF
    # Se existir SECRET_KEY no .env, ela será usada.
    # Caso contrário, usa o valor "chave-padrao" apenas como fallback.
    SECRET_KEY = os.getenv("SECRET_KEY", "chave-padrao")

    # URL do banco de dados usada pelo SQLAlchemy
    # Pega do .env a variável DATABASE_URL, por exemplo:
    # "sqlite:///meubanco.db" ou "postgresql://user:senha@host/banco"
    # Se não existir, usa um banco SQLite básico como fallback.
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///fallback.db"  # usado caso o .env não defina DATABASE_URL
    )

    # Desativa o recurso de monitoramento de modificações,
    # que não é necessário e evita warnings no terminal.
    SQLALCHEMY_TRACK_MODIFICATIONS = False
