from flask import Flask, render_template, url_for, request, flash, redirect
from comunidadeimpressionadora.forms import FormCriarConta, FormLogin, FormEditarPeril
from comunidadeimpressionadora import app, database
from comunidadeimpressionadora.models import Usuario, Post
from comunidadeimpressionadora import bcrypt
from flask_login import login_user, logout_user, current_user, login_required 


lista_usuarios = ['Rony', 'Thiago', 'Franzini', 'Souza']

@app.route('/')
def home():
    return render_template('home.html')


@app.route('/contato')
def contato():
    return render_template('contato.html')


@app.route('/usuarios')
@login_required
def usuarios():
    return render_template('usuarios.html', lista_usuarios=lista_usuarios)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form_login = FormLogin()
    form_criarconta = FormCriarConta()
    if form_login.validate_on_submit() and "botao_submit_login" in request.form:
        usuario = Usuario.query.filter_by(email=form_login.email.data).first()
        if usuario and bcrypt.check_password_hash(usuario.senha, form_login.senha.data):
            login_user(usuario, remember=form_login.lembrar_dados.data)
            flash(f"Login feito com sucesso no e-mail {form_login.email.data}!", 'alert-success')
            par_next = request.args.get('next')
            if par_next:
                return redirect(par_next)
            else:
                return redirect(url_for('home'))
        else:
            flash("Falha no login. Verifique o e-mail e a senha.", 'alert-danger')
    if form_criarconta.validate_on_submit() and "botao_submit_criarconta" in request.form:
        # criar um usuário e salvar no banco de dados fazer commit
        senha_criptografada = bcrypt.generate_password_hash(form_criarconta.senha.data).decode('utf-8')
        usuario = Usuario(username=form_criarconta.username.data, email=form_criarconta.email.data, senha=senha_criptografada) # type: ignore
        database.session.add(usuario)
        database.session.commit()
        flash(f"Conta criada com sucesso para o usuário {form_criarconta.email.data}!", 'alert-success')
        return redirect(url_for('home'))
    return render_template('login.html', form_login=form_login, form_criarconta=form_criarconta)  


@app.route('/sair')
@login_required
def sair():
    logout_user()
    flash("Logout realizado com sucesso!", 'alert-success')
    return redirect(url_for('home'))


@app.route('/perfil')
@login_required
def perfil():
    foto_perfil = url_for('static', filename='fotos_perfil/{}'.format(current_user.foto_perfil))
    return render_template('perfil.html', foto_perfil=foto_perfil)


@app.route('/post/criar')
@login_required
def criar_post():
    return render_template('criarpost.html')


@app.route('/perfil/editar', methods=['GET', 'POST'])
@login_required
def editar_perfil():
    form =  FormEditarPeril()
    if form.validate_on_submit():
        current_user.email = form.email.data
        current_user.username = form.username.data
        database.session.commit()
        flash("Perfil atualizado com sucesso!", 'alert-success')
        return redirect(url_for('perfil'))
    elif request.method == 'GET':
        form.email.data = current_user.email
        form.username.data = current_user.username
    foto_perfil = url_for('static', filename='fotos_perfil/{}'.format(current_user.foto_perfil))
    return render_template('editarperfil.html', foto_perfil=foto_perfil, form=form)