from comunidadeimpressionadora import app, database
from comunidadeimpressionadora.models import Usuario, Post

with app.app_context():
    database.drop_all()
    database.create_all()

# with app.app_context():
#     usuario = Usuario(username='Rony', email='rony@example.com', senha='senha123', cursos='Python, Flask')

#     database.session.add(usuario)
#     database.session.commit()

# with app.app_context():
#     meus_usuarios = Usuario.query.all()        
#     print(meus_usuarios.email)