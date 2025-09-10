from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class PessoaFisica(Base):
    __tablename__ = 'pessoa_fisica'

    id = Column(Integer, primary_key=True, autoincrement=True)
    renda_mensal = Column(Float, nullable=False)
    idade = Column(Integer, nullable=False)
    nome_completo = Column(String, nullable=False)
    celular = Column(String, nullable=False)
    email = Column(String, nullable=False)
    categoria = Column(String, nullable=False)
    saldo = Column(Float, nullable=False)
    