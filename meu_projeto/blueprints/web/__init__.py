from flask import Blueprint

# Criação de um Blueprint chamado "web".
# Blueprint é usado para organizar rotas em módulos separados,
# deixando o projeto mais organizado.
#
# Parâmetros:
# - "web": nome interno do Blueprint
# - __name__: referência ao módulo atual (necessário para localização de arquivos)
# - template_folder: caminho personalizado para a pasta de templates HTML
#   Aqui ele aponta para "../../templates", ou seja, duas pastas acima.
web_bp = Blueprint("web", __name__, template_folder="../../templates")

# Importa as rotas associadas a este blueprint.
# Esse import não é usado diretamente, mas é essencial para registrar
# as rotas dentro do Blueprint.
#
# O comentário "# noqa: F401" serve para avisar o linter que esse import
# é intencional, mesmo que a variável não seja usada no código.
from . import routes  # noqa: F401
