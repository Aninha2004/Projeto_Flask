from flask_wtf import FlaskForm
# FlaskForm é a classe base usada para criar formulários com Flask-WTF

from wtforms import StringField, PasswordField, SubmitField, FloatField
# Importa os tipos de campos que serão usados nos formulários:
# - StringField: campo de texto
# - PasswordField: campo para senha
# - SubmitField: botão de enviar
# - FloatField: campo numérico com ponto flutuante (ex: salário)

from wtforms.validators import DataRequired, Email, Length, Optional
# Validadores usados para garantir que os dados estejam corretos:
# - DataRequired: campo obrigatório
# - Email: exige um formato válido de e-mail
# - Length: define tamanho mínimo/máximo
# - Optional: o campo pode ser vazio (não obrigatório)


# ---------------------------
# FORMULÁRIO DE LOGIN
# ---------------------------
class LoginForm(FlaskForm):
    # Campo de usuário (texto simples) — obrigatório
    username = StringField("Usuário", validators=[DataRequired()])

    # Campo de senha — obrigatório
    password = PasswordField("Senha", validators=[DataRequired()])

    # Botão para enviar o formulário
    submit = SubmitField("Entrar")


# ---------------------------
# FORMULÁRIO DE REGISTRO DE USUÁRIO
# ---------------------------
class RegistroForm(FlaskForm):
    # Nome de usuário — obrigatório com mínimo de 3 caracteres
    username = StringField("Usuário", validators=[DataRequired(), Length(min=3)])

    # Senha — obrigatória com mínimo de 4 caracteres
    password = PasswordField("Senha", validators=[DataRequired(), Length(min=4)])

    # Botão para registrar novo usuário
    submit = SubmitField("Registrar")


# ---------------------------
# FORMULÁRIO DE FUNCIONÁRIO
# Usado para criar/editar funcionários no sistema
# ---------------------------
class FuncionarioForm(FlaskForm):
    # Nome — obrigatório
    nome = StringField("Nome", validators=[DataRequired()])

    # Cargo — obrigatório
    cargo = StringField("Cargo", validators=[DataRequired()])

    # Salário — campo numérico, obrigatório
    salario = FloatField("Salário", validators=[DataRequired()])

    # Email — opcional, mas se preenchido deve ser válido
    email = StringField("Email", validators=[Optional(), Email()])

    # Botão de salvar
    submit = SubmitField("Salvar")
