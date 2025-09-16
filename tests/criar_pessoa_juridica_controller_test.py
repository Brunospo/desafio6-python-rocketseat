import sys
sys.path.append('../')

from src.controllers.criar_pessoa_juridica_controller import CriarPessoaJuridicaController

class MockPessoaJuridicaRepository:
    def cadastrar_pessoa_juridica(self, faturamento, idade, nome_fantasia, celular, email_corporativo, categoria, saldo) -> None:
        pass

def test_criar_pessoa_juridica_controller() -> None:
    pessoa_juridica_controller = CriarPessoaJuridicaController(MockPessoaJuridicaRepository())
    dados_pessoa_juridica = {
    'faturamento': 1000,
    'idade': 20,
    'nome_fantasia': 'Jhon',
    'celular': '17 77777 7777',
    'email_corporativo': 'teste@email.com',
    'categoria': 'Categoria A',
    'saldo': 5000
  }
    resultado = pessoa_juridica_controller.criar_pessoa(dados_pessoa_juridica)
    assert resultado["data"]["type"] == 'Pessoa Juridica'
    assert resultado["data"]["count"] == 1
    assert resultado["data"]["attributes"] == dados_pessoa_juridica
