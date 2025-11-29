from flask import render_template, redirect, url_for, flash, request
# render_template = renderiza arquivos HTML
# redirect = redireciona o usuário para outra rota
# url_for = gera URLs com base no nome da função
# flash = envia mensagens rápidas para o usuário (ex: sucesso, erro)
# request = acessa dados enviados pelo navegador (formulário, etc.)

from flask_login import login_user, logout_user, login_required, current_user
# login_user = realiza login de um usuário
# logout_user = encerra a sessão
# login_required = protege rotas que só podem ser acessadas logado
# current_user = representa o usuário atualmente logado

from extensions import db, login_manager
# db = conexão/configuração do banco de dados
# login_manager = gerencia autenticação do Flask-Login

from models import User, Funcionario
# User = modelo de usuário do sistema
# Funcionario = modelo de funcionário cadastrado

from .forms import LoginForm, RegistroForm, FuncionarioForm
# Importa os formulários usados nas páginas HTML

from . import web_bp
# Importa o Blueprint responsável pelas rotas da interface web


# ---------------------------------------------------------
# Função usada pelo Flask-Login para carregar usuários logados
# ---------------------------------------------------------
@login_manager.user_loader
def load_user(user_id):
    # Retorna o usuário com base no ID fornecido pelo Flask-Login
    return User.query.get(int(user_id))


# ---------------------------------------------------------
# ROTA PRINCIPAL: redireciona baseado no login do usuário
# ---------------------------------------------------------
@web_bp.route("/")
def index():
    # Se o usuário estiver logado, vai direto para a lista de funcionários
    if current_user.is_authenticated:
        return redirect(url_for("web.lista_funcionarios"))

    # Caso contrário, vai para a página de login
    return redirect(url_for("web.login"))


# ---------------------------------------------------------
# ROTA DE LOGIN
# ---------------------------------------------------------
@web_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()  # cria o formulário

    # Se o formulário foi enviado e está válido
    if form.validate_on_submit():
        # Procura o usuário pelo username digitado
        user = User.query.filter_by(username=form.username.data).first()

        # Verifica se o usuário existe e se a senha está correta
        if user and user.check_password(form.password.data):
            login_user(user)  # realiza o login
            flash("Login realizado com sucesso.", "success")
            return redirect(url_for("web.lista_funcionarios"))

        # Caso usuário ou senha estejam incorretos
        flash("Usuário ou senha incorretos.", "danger")

    # Renderiza o HTML do login
    return render_template("login.html", form=form)


# ---------------------------------------------------------
# ROTA DE LOGOUT
# ---------------------------------------------------------
@web_bp.route("/logout")
@login_required
def logout():
    logout_user()  # Finaliza sessão
    flash("Você saiu.", "info")
    return redirect(url_for("web.login"))


# ---------------------------------------------------------
# ROTA DE REGISTRO — APENAS ADMINISTRADORES PODEM ACESSAR
# ---------------------------------------------------------
@web_bp.route("/registro", methods=["GET", "POST"])
@login_required
def registro():
    # Apenas administradores podem acessar
    if not current_user.is_admin:
        flash("Acesso permitido apenas para administradores.", "danger")
        return redirect(url_for("web.lista_funcionarios"))

# ---------------------------------------------------------
# LISTA DE FUNCIONÁRIOS
# ---------------------------------------------------------
@web_bp.route("/funcionarios")
@login_required
def lista_funcionarios():
    # Busca todos os funcionários ordenados por nome
    funcionarios = Funcionario.query.order_by(Funcionario.nome).all()

    # Renderiza o template lista.html com os funcionários
    return render_template("lista.html", funcionarios=funcionarios)


# ---------------------------------------------------------
# CRIAÇÃO DE NOVO FUNCIONÁRIO
# ---------------------------------------------------------
@web_bp.route("/funcionarios/novo", methods=["GET", "POST"])
@login_required
def novo_funcionario():
    form = FuncionarioForm()

    if form.validate_on_submit():
        # Cria um novo funcionário com os dados do formulário
        f = Funcionario(
            nome=form.nome.data,
            cargo=form.cargo.data,
            salario=form.salario.data,
            email=form.email.data
        )

        # Salva no banco
        db.session.add(f)
        db.session.commit()

        flash("Funcionário criado.", "success")
        return redirect(url_for("web.lista_funcionarios"))

    # Renderiza o formulário no template editar.html
    return render_template("editar.html", form=form)


# ---------------------------------------------------------
# EDIÇÃO DE FUNCIONÁRIO EXISTENTE
# ---------------------------------------------------------
@web_bp.route("/funcionarios/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar_funcionario(id):
    # Busca o funcionário, erro 404 caso não exista
    f = Funcionario.query.get_or_404(id)

    # Preenche o formulário automaticamente com os dados do funcionário
    form = FuncionarioForm(obj=f)

    if form.validate_on_submit():
        # Atualiza os dados do funcionário com os dados do formulário
        form.populate_obj(f)
        db.session.commit()
        flash("Funcionário atualizado.", "success")
        return redirect(url_for("web.lista_funcionarios"))

    # Renderiza o formulário com o funcionário atual
    return render_template("editar.html", form=form, funcionario=f)


# ---------------------------------------------------------
# EXCLUIR FUNCIONÁRIO (POST para evitar exclusões acidentais)
# ---------------------------------------------------------
@web_bp.route("/funcionarios/<int:id>/delete", methods=["POST"])
@login_required
def deletar_funcionario(id):
    # Busca funcionário
    f = Funcionario.query.get_or_404(id)

    # Remove do banco
    db.session.delete(f)
    db.session.commit()

    flash("Funcionário deletado.", "info")
    return redirect(url_for("web.lista_funcionarios"))
