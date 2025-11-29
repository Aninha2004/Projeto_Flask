# 📘 Sistema de Gerenciamento de Funcinarios – README

Este arquivo README contém instruções claras e diretas para executar o projeto, além de incluir **espaços reservados para screenshots** onde você poderá inserir imagens do seu sistema.

---

# 📌 **1. Sobre o Projeto**

Este é um sistema desenvolvido com **Flask**, utilizando arquitetura modular, integração com banco de dados via SQLAlchemy, autenticação com Flask-Login e formulários com Flask-WTF.

O sistema possui:

* Login e autenticação de usuários
* Cadastro de funcionários
* Painel web separado por Blueprints
* Banco de dados configurado
* Teste de conexão disponível

---

# 📌 **2. Tecnologias Utilizadas**

### 🔹 Linguagem e Servidor
- **Python 3.x**
- **Werkzeug** — servidor interno e ferramentas HTTP do Flask

### 🔹 Framework Web
- **Flask 3.x** — framework principal da aplicação
- **Jinja2** — motor de templates utilizado para renderizar HTML
- **MarkupSafe** — proteção contra injeção de código em templates

### 🔹 Banco de Dados
- **SQLite** (arquivo `instance/meu_banco.db`)
- **SQLAlchemy** — ORM para manipulação do banco
- **Flask-SQLAlchemy** — integração do SQLAlchemy com Flask
- **greenlet** — dependência interna do SQLAlchemy

### 🔹 Drivers de Banco (opcionais, presentes no projeto)
- **psycopg2-binary** — conexão com PostgreSQL
- **PyMySQL** — conexão com MySQL/MariaDB

*(mesmo que não use PostgreSQL/MySQL agora, eles estão instalados)*

### 🔹 Formulários e Segurança
- **Flask-WTF** — formulários, validações e proteção CSRF
- **WTForms** — sistema de formulários
- **email-validator** — validação de e-mails
- **dnspython** — suporte ao email-validator

### 🔹 Autenticação
- **Flask-Login** — login, logout e gerenciamento de sessão

### 🔹 Dependências internas do Flask
- **click** — comandos de terminal (flask run)
- **itsdangerous** — gestão de tokens seguros
- **blinker** — sistema de sinais/eventos do Flask
- **colorama** — cores no terminal (Windows)

### 🔹 Utilidades
- **typing_extensions** — compatibilidade com novos tipos do Python


---

# 📌 **3. Estrutura do Projeto**

```
MEU_PROJETO/
│
├── blueprints/
│   ├── api/
│   │   ├── __pycache__/
│   │   ├── __init__.py
│   │   └── routes.py
│   │
│   └── web/
│       ├── __pycache__/
│       ├── __init__.py
│       ├── forms.py
│       └── routes.py
│
├── instance/
│   └── meu_banco.db
│
├── screenshots/
│   ├── Cadastro_funcionario.png
│   ├── Editar_funcionario.png
│   ├── Excluir_funcionario.png
│   ├── Tabela_usuarios.png
│   ├── Tabela_funcionarios.png
│   ├── tela_dashboard.png
│   └── tela_login.png
│
├── templates/
│   ├── editar.html
│   ├── layout.html
│   ├── lista.html
│   └── login.html
│
├── __pycache__/
├── .venv/
│
├── .env
├── app.py
├── config.py
├── create_tables.py
├── create_user.py
├── extensions.py
├── models.py
├── readme.md
├── requirements.txt
└── test_db.py

---

# 📌 **4. Configuração do Ambiente**

### ✅ 4.1 Criar ambiente virtual

```bash
python -m venv .venv
```

### ✅ 4.2 Ativar o ambiente virtual

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/Mac:**

```bash
source .venv/bin/activate
```

### ✅ 4.3 Instalar dependências

```bash
pip install -r requirements.txt
```

---

# 📌 **5. Configurar Banco de Dados**

Edite o arquivo **`config.py`** com sua URL de conexão, por exemplo:

```python
SQLALCHEMY_DATABASE_URI = "mysql+pymysql://usuario:senha@localhost/nome_banco"
```

Ou PostgreSQL:

```python
SQLALCHEMY_DATABASE_URI = "postgresql+psycopg2://usuario:senha@localhost/nome_banco"
```

### Criar tabelas:

```bash
python
>>> from app import app
>>> from extensions import db
>>> with app.app_context():
...     db.create_all()
```

---

# 📌 **6. Testar Conexão com Banco**

Execute:

```bash
python test_db.py
```

Retorno esperado:

```
✅ Conexão com o banco funcionando!
```

---

# 📌 **7. Executar o Servidor**

```bash
flask run
```

Ou:

```bash
python app.py
```

Servidor disponível em:

```
http://127.0.0.1:5000
```

---

# 📌 **8. Screenshots**

Abaixo estão espaços reservados onde você deve inserir suas imagens.

### 🖼️ Tela de Login

![Tela de Login](screenshots/tela_login.png)


### 🖼️ Dashboard

![Dashboard](screenshots/tela_dashboard.png)


### 🖼️ Cadastro de Funcionários

![Cadastro de Funcionário](screenshots/Cadastro_funcionario.png)

### 🖼️ Editar Funcionários

![Editar Funcionário](screenshots/Editar_funcionario.png)

### 🖼️ Excluir Funcionários

![Excluir Funcionário](screenshots/Excluir_funcionario.png)


### 🖼️ Banco funcionando

![Tabela de Funcionário](screenshots/Tabela_funcionarios.png)

![Tabela de usuários](screenshots/Tabela_usuarios.png)



# 📌 **9. Autor**

**Projeto desenvolvido por Ana Karoline.**

