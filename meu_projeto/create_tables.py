# create_tables.py
# Script usado para criar as tabelas do banco de dados manualmente.

# Importa a aplicação Flask já configurada
from app import app

# Importa a extensão do banco de dados (SQLAlchemy)
from extensions import db

# Importa os models do projeto
# Isso é necessário para que o SQLAlchemy reconheça as classes
# e consiga criar as tabelas correspondentes no banco.
import models   # importa seus models para que sejam registrados


# Abre um contexto da aplicação.
# Muitos recursos do Flask (como o banco) só funcionam dentro desse contexto.
with app.app_context():
    # Cria todas as tabelas definidas nos models do projeto
    db.create_all()

    # Mostra mensagem de sucesso no terminal
    print("Tabelas criadas com sucesso!")
