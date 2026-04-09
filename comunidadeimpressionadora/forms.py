from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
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

class FormEditarPeril(FlaskForm):
    username = StringField( 'Nome de Usuário', validators=[DataRequired()] )
    email = StringField( 'E-mail', validators=[DataRequired(), Email()] )
    botao_submit_editarperfil = SubmitField( 'Salvar Alterações' )