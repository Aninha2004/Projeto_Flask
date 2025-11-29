# Importa o app (instância criada em app.py pelo create_app())
# Isso é necessário para acessar o banco dentro do contexto da aplicação.
from app import app        

# Importa o objeto "db" (SQLAlchemy) inicializado no extensions.py
from extensions import db

# "text" permite executar comandos SQL brutos diretamente no banco.
from sqlalchemy import text

# Abre um contexto de aplicação do Flask.
# Sem isso, o banco de dados e outras extensões não funcionam fora de uma requisição.
with app.app_context():
    try:
        # Executa um comando SQL simples para testar se o banco responde.
        db.session.execute(text("SELECT 1"))

        # Se tudo der certo, imprime mensagem positiva.
        print("✅ Conexão com o banco funcionando!")
    except Exception as e:
        # Caso aconteça qualquer erro (ex.: banco offline, URL errada),
        # mostra a mensagem do erro.
        print("❌ Erro ao conectar:", e)
