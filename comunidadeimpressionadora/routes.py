from flask import Flask, render_template, url_for, request, flash, redirect
from comunidadeimpressionadora.forms import FormCriarConta, FormLogin
from comunidadeimpressionadora import app, database
from comunidadeimpressionadora.models import Usuario, Post
from comunidadeimpressionadora import bcrypt


lista_usuarios = ['Rony', 'Thiago', 'Franzini', 'Souza']

@app.route('/')
def home():
    return render_template('home.html')


@app.route('/contato')
def contato():
    return render_template('contato.html')


@app.route('/usuarios')
def usuarios():
    return render_template('usuarios.html', lista_usuarios=lista_usuarios)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form_login = FormLogin()
    form_criarconta = FormCriarConta()

    if form_login.validate_on_submit() and "botao_submit_login" in request.form:
        flash(f"Login feito com sucesso no e-mail {form_login.email.data}!", 'alert-success')
        return redirect(url_for('home'))
    if form_criarconta.validate_on_submit() and "botao_submit_criarconta" in request.form:
        # criar um usuário e salvar no banco de dados fazer commit
        senha_criptografada = bcrypt.generate_password_hash(form_criarconta.senha.data).decode('utf-8')
        usuario = Usuario(username=form_criarconta.username.data, email=form_criarconta.email.data, senha=senha_criptografada) # type: ignore
        database.session.add(usuario)
        database.session.commit()
        flash(f"Conta criada com sucesso para o usuário {form_criarconta.email.data}!", 'alert-success')
        return redirect(url_for('home'))
    return render_template('login.html', form_login=form_login, form_criarconta=form_criarconta)    