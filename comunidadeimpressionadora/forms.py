from flask_login import current_user
from flask_wtf.file import FileField, FileAllowed
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, TextAreaField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from comunidadeimpressionadora.models import Usuario


class FormCriarConta(FlaskForm):
    username = StringField( 'Nome de Usuário', validators=[DataRequired()] )
    email = StringField( 'E-mail', validators=[DataRequired(), Email()] )
    senha = PasswordField( 'Senha', validators=[DataRequired(), Length(6, 20)] )
    confirmacao_senha = PasswordField( 'Confirmação de Senha', validators=[DataRequired(), EqualTo('senha', message='As senhas devem coincidir.')])
    botao_submit_criarconta = SubmitField( 'Criar Conta' )

    def validate_email(self, email):
        usuario = Usuario.query.filter_by(email=email.data).first()
        if usuario:
            raise ValidationError('E-mail já cadastrado. Por favor, escolha outro e-mail.')

class FormLogin(FlaskForm):
    email = StringField( 'E-mail', validators=[DataRequired(), Email()] )
    senha = PasswordField( 'Senha', validators=[DataRequired()] )
    lembrar_dados = BooleanField( 'Lembrar meus dados de acesso' )
    botao_submit_login = SubmitField( 'Fazer Login' )

class FormEditarPerfil(FlaskForm):
    username = StringField( 'Nome de Usuário', validators=[DataRequired()] )
    email = StringField( 'E-mail', validators=[DataRequired(), Email()] )
    foto_perfil = FileField( 'Atualizar Foto de Perfil', validators=[FileAllowed(['jpg', 'png'], 'Apenas imagens JPG e PNG são permitidas.')])

    curso_excel = BooleanField('Excel Impressionador')
    curso_powerbi = BooleanField('Power BI Impressionador')
    curso_python = BooleanField('Python Impressionador')
    curso_vba = BooleanField('VBA Impressionador')
    curso_power_point = BooleanField('Power Point Impressionador')
    curso_sql = BooleanField('SQL Impressionador')

    botao_submit_editarperfil = SubmitField( 'Salvar Alterações' )

    def validate_email(self, email):
        if current_user.email != email.data:
            usuario = Usuario.query.filter_by(email=email.data).first()
            if usuario:
                raise ValidationError('E-mail já cadastrado. Por favor, escolha outro e-mail.')
            

class FormCriarPost(FlaskForm):
    titulo = StringField('Título do Post', validators=[DataRequired(), Length(5, 140)])
    corpo = TextAreaField('Escreva seu post', validators=[DataRequired()])
    botao_submit_criarpost = SubmitField('Criar Post')