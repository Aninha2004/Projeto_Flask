from flask import jsonify, request
from extensions import db
from models import Funcionario
from . import api_bp

# Função auxiliar que transforma um objeto Funcionario em um dicionário
# para poder ser convertido em JSON na resposta da API
def funcionario_to_dict(f):
    return {
        "id": f.id,
        "nome": f.nome,
        "cargo": f.cargo,
        "salario": f.salario,
        "email": f.email
    }

# -------------------------------
# ROTA: GET /funcionarios
# Lista todos os funcionários
# -------------------------------
@api_bp.get("/funcionarios")
def api_listar():
    # Busca todos os registros da tabela Funcionario
    funcionarios = Funcionario.query.all()

    # Retorna a lista convertida em JSON
    return jsonify([funcionario_to_dict(f) for f in funcionarios]), 200


# -------------------------------------------
# ROTA: GET /funcionarios/<id>
# Obtém um único funcionário pelo ID
# -------------------------------------------
@api_bp.get("/funcionarios/<int:id>")
def api_obter(id):
    # Busca um funcionário pelo ID ou retorna erro 404 se não existir
    f = Funcionario.query.get_or_404(id)

    # Retorna o funcionário convertido em JSON
    return jsonify(funcionario_to_dict(f)), 200


# -------------------------------------------
# ROTA: POST /funcionarios
# Cria um novo funcionário
# -------------------------------------------
@api_bp.post("/funcionarios")
def api_criar():
    # Pega os dados enviados no corpo da requisição (JSON)
    dados = request.get_json() or {}

    # Lista de campos obrigatórios
    required = ["nome", "cargo", "salario"]

    # Verifica se todos os campos obrigatórios foram enviados
    for r in required:
        if r not in dados:
            return jsonify({"error": f"Campo '{r}' é obrigatório."}), 400

    # Cria o objeto Funcionario com os dados recebidos
    f = Funcionario(
        nome=dados.get("nome"),
        cargo=dados.get("cargo"),
        salario=dados.get("salario"),
        email=dados.get("email"),
    )

    # Adiciona ao banco
    db.session.add(f)
    db.session.commit()

    # Retorna mensagem com o ID do novo funcionário criado
    return jsonify({"message": "Funcionário criado", "id": f.id}), 201


# -------------------------------------------
# ROTA: PUT /funcionarios/<id>
# Atualiza um funcionário existente
# -------------------------------------------
@api_bp.put("/funcionarios/<int:id>")
def api_editar(id):
    # Busca o funcionário ou retorna erro 404
    f = Funcionario.query.get_or_404(id)

    # Recebe os dados enviados na requisição
    dados = request.get_json() or {}

    # Atualiza apenas os campos enviados que realmente existem no modelo
    for chave, valor in dados.items():
        if hasattr(f, chave):
            setattr(f, chave, valor)

    # Salva as alterações
    db.session.commit()

    return jsonify({"message": "Funcionário atualizado"}), 200


# -------------------------------------------
# ROTA: DELETE /funcionarios/<id>
# Remove um funcionário pelo ID
# -------------------------------------------
@api_bp.delete("/funcionarios/<int:id>")
def api_deletar(id):
    # Busca o funcionário ou retorna erro 404
    f = Funcionario.query.get_or_404(id)

    # Remove o funcionário do banco
    db.session.delete(f)
    db.session.commit()

    return jsonify({"message": "Funcionário deletado"}), 200
