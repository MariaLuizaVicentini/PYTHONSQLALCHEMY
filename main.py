from sqlalchemy import create_engine, Column, String, Integer

from sqlalchemy.orm import sessionmaker, declarative_base

# cria db
db = create_engine("sqlite:///meubanco.db")

# criar sessao
Session = sessionmaker(bind=db)
session = Session()

# classse, tabelas do DB sao subclasses dela
Base = declarative_base()
# TABELAS
class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String, )
    email = Column("email", String)
    senha = Column("senha", String)

    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

Base.metadata.create_all(bind=db)


# CRUD

#===== C - Create ===========#
# # criando um registro na tabela usuarios
# usuario = Usuario(nome="malu", email="vicentinimalu1@gmail.com", senha="123123123")
# # add obj
# session.add(usuario)
# # envia atraves da sessap
# session.commit()

#===== R - Read ===========#
# lista_usuarios = session.query(Usuario).all()

#busca na tabela usuarios filtrando pelo email, retorna o primeiro registro que encontrar 
usuario_malu = session.query(Usuario).filter_by(email="vicentinimalu1@gmail.com").first()
print(usuario_malu.nome)
print(usuario_malu.email)
print(usuario_malu.senha)

#===== U - Update ===========#
# usuario_malu.nome = "Maluzeira"
# session.add(usuario_malu)
# session.commit()

#======= D - Delete=======#
session.delete(usuario_malu)
session.commit()
