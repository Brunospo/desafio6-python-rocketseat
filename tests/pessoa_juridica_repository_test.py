import sys
sys.path.append('../')

from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
import pytest

db_connection_handler.connect_to_db()

# #teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_cadastrar_pessoa_juridica() -> None:
    repo = PessoaJuridicaRepository(db_connection_handler)

    faturamento = 50000 
    idade = 25
    nome_fantasia = "Jhon Doe Enterprise"
    celular = "14 44444 4444"
    email = "teste_email@enterprise.com"
    categoria = "categoria A" 
    saldo = 2000

    repo.cadastrar_pessoa_juridica(faturamento, idade, nome_fantasia, celular, email, categoria, saldo)

# #teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_buscar_pessoa_juridica() -> None:
    repo = PessoaJuridicaRepository(db_connection_handler)

    nome_fantasia = "Jhon Doe Enterprise"

    pessoa = repo.buscar_pessoa_juridica(nome_fantasia)
    print(pessoa.nome_fantasia)

# #teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_listar_pessoa_juridica() -> None:
    repo = PessoaJuridicaRepository(db_connection_handler)

    pessoas = repo.listar_pessoa_juridica()
    print(pessoas)

# #teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_consultar_saldo_pessoa_juridica() -> None:
    repo = PessoaJuridicaRepository(db_connection_handler)

    nome_fantasia = "Jhon Doe Enterprise"
    pessoa = repo.buscar_pessoa_juridica(nome_fantasia)
    saldo = repo.consultar_saldo(pessoa)
    print(saldo)

# #teste de integração
@pytest.mark.skip(reason='integracao com o banco')
def test_sacar_dinheiro_pessoa_juridica() -> None:
    repo = PessoaJuridicaRepository(db_connection_handler)

    nome_fantasia = "Jhon Doe Enterprise"
    pessoa = repo.buscar_pessoa_juridica(nome_fantasia)
    repo.sacar_dinheiro(100, pessoa)
