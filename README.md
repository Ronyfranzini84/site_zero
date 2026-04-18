# Comunidade Impressionadora

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_App-black?style=for-the-badge&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-0f80cc?style=for-the-badge&logo=sqlite)
![Status](https://img.shields.io/badge/Status-Em%20desenvolvimento-success?style=for-the-badge)

Aplicação web construída com Flask para simular uma comunidade online, onde usuários podem criar conta, entrar na plataforma, personalizar o perfil e compartilhar publicações.

---

## 📖 Sobre o projeto

Este projeto foi desenvolvido com foco em prática de desenvolvimento web com Python e Flask, explorando conceitos importantes como:

- autenticação de usuários
- banco de dados com SQLite
- formulários com validação
- upload de imagens
- organização com rotas, modelos e templates

É uma aplicação simples, mas bastante útil para consolidar a base de um sistema web completo.

---

## ✨ Funcionalidades

### Usuários
- criação de conta
- login e logout
- atualização de nome e e-mail
- alteração da foto de perfil
- seleção de cursos de interesse

### Publicações
- criação de posts
- edição de posts do próprio autor
- exclusão de posts
- feed com posts mais recentes

### Plataforma
- página inicial pública
- página de contato
- listagem de usuários cadastrados
- controle de acesso com autenticação

---

## 🛠️ Tecnologias utilizadas

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-WTF
- WTForms
- SQLite
- Pillow
- HTML5
- CSS3
- Jinja2

---

## 📂 Estrutura do projeto

```text
site_do_zero/
├── main.py
├── README.md
├── requirements.txt
├── test.py
├── comunidadeimpressionadora/
│   ├── __init__.py
│   ├── forms.py
│   ├── models.py
│   ├── routes.py
│   ├── static/
│   │   ├── main.css
│   │   └── fotos_perfil/
│   └── templates/
│       ├── base.html
│       ├── home.html
│       ├── login.html
│       ├── perfil.html
│       └── ...
└── instance/
```

---

## ▶️ Como executar localmente

### 1. Clonar o repositório

```bash
git clone https://github.com/Ronyfranzini84/site_zero.git
cd site_do_zero
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

No Windows:

```bash
.venv\Scripts\activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Criar o banco de dados

```bash
python test.py
```

### 6. Iniciar o servidor

```bash
python main.py
```

A aplicação ficará disponível em:

```text
http://127.0.0.1:5000/
```

---

## 🗄️ Banco de dados

A aplicação utiliza SQLite como banco de dados local.

- arquivo principal do banco: comunidade.db
- configuração usada: sqlite:///comunidade.db

---

## 🔐 Recursos implementados

- autenticação com sessão de usuário
- senhas protegidas com hash
- rotas protegidas com login obrigatório
- upload e redimensionamento de imagem de perfil
- relacionamento entre usuários e posts

---

## 🌐 Deploy

Este projeto pode ser publicado facilmente em plataformas como:

- Render
- PythonAnywhere
- Railway

Para produção, o ideal é:

- usar variáveis de ambiente para chave secreta
- desativar o modo debug
- configurar um banco de dados externo, se necessário

---

## 🚀 Melhorias futuras

- paginação do feed
- comentários nas postagens
- recuperação de senha
- curtidas e interações
- painel administrativo
- responsividade mais avançada

---

## 👨‍💻 Autor

Projeto desenvolvido por Rony Franzini para fins de estudo e prática com Flask.

