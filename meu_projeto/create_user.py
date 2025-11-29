# create_user.py
# Script útil para criar um usuário manualmente no banco de dados,
# normalmente usado para criar o usuário administrador inicial.

# Importa a aplicação Flask já configurada
from app import app

# Importa o banco de dados (SQLAlchemy)
from extensions import db

# Importa o model User, que representa a tabela de usuários
from models import User

# Todo acesso ao banco requer um contexto da aplicação
with app.app_context():
    
    # Cria um objeto User com os dados desejados
    u = User(
        username="admin",         # nome de usuário
        email="admin@gmail.com"   # email do usuário
    )

    # Define a senha do usuário utilizando hashing
    # (o método set_password cuida de transformar a senha em hash)
    u.set_password("1234")  # você pode trocar por qualquer senha desejada

    # Adiciona o usuário à sessão do banco
    db.session.add(u)

    # Salva definitivamente o usuário no banco de dados
    db.session.commit()

    # Mensagem exibida no terminal
    print("Usuário admin criado com sucesso!")
