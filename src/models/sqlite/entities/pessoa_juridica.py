from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class PessoaJuridica(Base):
    __tablename__ = 'pessoa_juridica'

    id = Column(Integer, primary_key=True, autoincrement=True)
    faturamento = Column(Float, nullable=False)
    idade = Column(Integer, nullable=False)
    nome_fantasia = Column(String, nullable=False)
    celular = Column(String, nullable=False)
    email_corporativo = Column(String, nullable=False)
    categoria = Column(String, nullable=False)
    saldo = Column(Float, nullable=False)
    