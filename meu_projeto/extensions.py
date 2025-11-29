from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_wtf import CSRFProtect

# Instância do SQLAlchemy, responsável pela comunicação com o banco de dados.
# Ela será inicializada dentro do app Flask no create_app().
db = SQLAlchemy()

# Gerenciador de login do Flask-Login.
# Ele cuida de sessões, autenticação e proteção de rotas com login_required.
login_manager = LoginManager()

# Proteção contra ataques CSRF (Cross-Site Request Forgery).
# Ele adiciona automaticamente tokens CSRF em formulários POST.
csrf = CSRFProtect()


# Configura qual rota deve ser usada para redirecionar usuários
# que tentam acessar páginas protegidas SEM estar logados.
login_manager.login_view = "web.login"
# Aqui "web.login" refere-se ao blueprint 'web' e à função 'login'.

# Mensagem exibida automaticamente quando o usuário tenta acessar
# uma página protegida sem estar autenticado.
login_manager.login_message = "Faça login para acessar esta página."
