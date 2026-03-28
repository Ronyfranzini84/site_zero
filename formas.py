from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length 

class FormCriarConta(FlaskForm):
    username = StringField( 'Nome de Usuário', validators=[DataRequired()] )
    email = StringField( 'E-mail', validators=[DataRequired(), Email()] )
    senha = PasswordField( 'Senha', validators=[DataRequired(), Length(min=6)] )
    confirmacao_senha = PasswordField( 'Confirmação de Senha', validators=[DataRequired(), EqualTo('senha', message='As senhas devem coincidir.')])
    botao_submit_criarconta = SubmitField( 'Criar Conta' )


class FormLogin(FlaskForm):
    email = StringField( 'E-mail', validators=[DataRequired(), Email()] )
    senha = PasswordField( 'Senha', validators=[DataRequired()] )
    botao_submit_login = SubmitField( 'Fazer Login' )

