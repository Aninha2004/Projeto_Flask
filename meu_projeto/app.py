# Importa o Flask para criar a aplicação
from flask import Flask

# Importa as configurações do projeto (chave secreta, banco etc.)
from config import Config

# Importa as extensões inicializadas (db, login, csrf)
from extensions import db, login_manager, csrf

# Importa os blueprints (módulos separados de rotas)
from blueprints.web import web_bp
from blueprints.api import api_bp


def create_app():
    """
    Função responsável por criar e configurar a aplicação Flask.
    Segue o padrão Factory, muito usado em projetos maiores.
    """
    
    # Cria a aplicação, indicando onde ficam os arquivos estáticos e templates
    app = Flask(
        __name__,
        static_folder="static",        # Pasta de arquivos estáticos (CSS, JS, imagens)
        template_folder="templates"    # Pasta onde ficam os arquivos HTML
    )
    
    # Carrega configurações do arquivo Config (chave secreta, banco, etc.)
    app.config.from_object(Config)

    # ---- Inicialização das extensões ----
    
    # Liga a conexão do SQLAlchemy à aplicação
    db.init_app(app)

    # Ativa o login manager (controle de sessão, usuário logado)
    login_manager.init_app(app)

    # Habilita proteção CSRF para formulários
    csrf.init_app(app)

    # ---- Registro dos Blueprints (módulos de rotas) ----
    
    # Rotas da interface web (HTML)
    app.register_blueprint(web_bp)

    # Rotas da API (retorna JSON), com prefixo /api
    app.register_blueprint(api_bp, url_prefix="/api")

    # Cria as tabelas do banco de dados automaticamente
    with app.app_context():
        db.create_all()

    # Retorna a aplicação configurada
    return app


# Cria a aplicação chamando a função acima
app = create_app()


# Se o arquivo for executado diretamente, inicia o servidor Flask
if __name__ == "__main__":
    app.run(debug=True)  # debug=True recarrega o app automaticamente ao editar código
