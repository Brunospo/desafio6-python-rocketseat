import sys
sys.path.append('../')

from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
import pytest

db_connection_handler.connect_to_db()

#teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_cadastrar_pessoa_fisica() -> None:
    repo = PessoaFisicaRepository(db_connection_handler)

    renda_mensal = 5000 
    idade = 25
    nome_completo = "Jhon Doe"
    celular = "14 44444 4444"
    email = "teste_email@teste.com"
    categoria = "categoria D" 
    saldo = 2000

    repo.cadastrar_pessoa_fisica(renda_mensal, idade, nome_completo, celular, email, categoria, saldo)

#teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_buscar_pessoa_fisica() -> None:
    repo = PessoaFisicaRepository(db_connection_handler)

    nome_completo = "Jhon Doe"

    pessoa = repo.buscar_pessoa_fisica(nome_completo)
    print(pessoa.nome_completo)

#teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_listar_pessoa_fisica() -> None:
    repo = PessoaFisicaRepository(db_connection_handler)

    pessoas = repo.listar_pessoa_fisica()
    print(pessoas)

#teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_consultar_saldo() -> None:
    repo = PessoaFisicaRepository(db_connection_handler)

    nome_completo = "Jhon Doe"
    pessoa = repo.buscar_pessoa_fisica(nome_completo)
    saldo = repo.consultar_saldo(pessoa)
    print(saldo)

#teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_sacar_dinheiro() -> None:
    repo = PessoaFisicaRepository(db_connection_handler)

    nome_completo = "Jhon Doe"
    pessoa = repo.buscar_pessoa_fisica(nome_completo)
    repo.sacar_dinheiro(100, pessoa)
