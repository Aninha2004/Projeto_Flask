from extensions import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

# -----------------------------
# Modelo de Usuário (User)
# -----------------------------
# Esta classe representa os usuários do sistema.
# Ela herda de db.Model (tabela do banco) e UserMixin (regras de login).
class User(db.Model, UserMixin):

    # Coluna "id": chave primária única.
    id = db.Column(db.Integer, primary_key=True)

    # Nome de usuário — deve ser único e obrigatório.
    username = db.Column(db.String(120), unique=True, nullable=False)

    # Email do usuário — também deve ser único e obrigatório.
    email = db.Column(db.String(120), unique=True, nullable=False)

    # Hash da senha — armazenamos somente o hash, nunca a senha real.
    password_hash = db.Column(db.String(255), nullable=False)

    # Método para definir a senha do usuário.
    # Ele recebe uma senha normal e converte para hash seguro.
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    # Método para verificar uma senha.
    # Compara a senha digitada com o hash salvo no banco.
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# -----------------------------
# Modelo de Funcionário
# -----------------------------
# Representa um funcionário cadastrado no sistema.
class Funcionario(db.Model):

    # Chave primária
    id = db.Column(db.Integer, primary_key=True)

    # Nome do funcionário — obrigatório
    nome = db.Column(db.String(120), nullable=False)

    # Cargo do funcionário — obrigatório
    cargo = db.Column(db.String(120), nullable=False)

    # Salário — obrigatorio, tipo float (aceita números decimais)
    salario = db.Column(db.Float, nullable=False)

    # Email — obrigatório e único
    email = db.Column(db.String(120), unique=True, nullable=False)
