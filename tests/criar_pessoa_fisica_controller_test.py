import sys
sys.path.append('../')

from src.controllers.criar_pessoa_fisica_controller import CriarPessoaFisicaController
import pytest

class MockPessoaFisicaRepository:
    def cadastrar_pessoa_fisica(self, renda_mensal, idade, nome_completo, celular, email, categoria, saldo):
        pass

def test_criar_pessoa_fisica_controller() -> None:
    pessoa_fisica_controller = CriarPessoaFisicaController(MockPessoaFisicaRepository())
    dados_pessoa_fisica = {
    'renda_mensal': 1000,
    'idade': 20,
    'nome_completo': 'Jhon',
    'celular': '17 77777 7777',
    'email': 'teste@email.com',
    'categoria': 'Categoria A',
    'saldo': 5000
  }
    resultado = pessoa_fisica_controller.criar_pessoa(dados_pessoa_fisica)
    assert resultado["data"]["type"] == 'Pessoa Fisica'
    assert resultado["data"]["count"] == 1
    assert resultado["data"]["attributes"] == dados_pessoa_fisica

def test_criar_pessoa_fisica_controller_error():
    pessoa_fisica_controller = CriarPessoaFisicaController(MockPessoaFisicaRepository())

    dados_pessoa_fisica = {
    'renda_mensal': 1000,
    'idade': 20,
    'nome_completo': 'Jhon 99',
    'celular': '17 77777 7777',
    'email': 'teste@email.com',
    'categoria': 'Categoria A',
    'saldo': 5000
  }
    
    with pytest.raises(Exception):
        pessoa_fisica_controller.criar_pessoa(dados_pessoa_fisica)
