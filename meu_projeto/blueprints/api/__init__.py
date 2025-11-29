from flask import Blueprint

# Cria um Blueprint chamado "api".
# Um Blueprint permite organizar o código do Flask em módulos separados,
# facilitando a criação de rotas agrupadas (por exemplo, rotas da API).
api_bp = Blueprint("api", __name__)

# Importa o arquivo 'routes' dentro do mesmo diretório.
# Esse import é necessário para registrar as rotas no Blueprint.
# O comentário "# noqa: F401" diz ao linter para ignorar o aviso
# de "import não utilizado", porque esse import serve apenas
# para carregar as rotas, mesmo sem ser usado diretamente.
from . import routes  # noqa: F401
