import sys
sys.path.append('../')

from src.controllers.sacar_dinheiro_pessoa_fisica_controller import SacarDinheiroPessoaFisicaController
from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from src.erros.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError
from src.erros.errors_types.http_bad_request import HttpBadRequestError
from src.erros.errors_types.http_not_found import HttpNotFoundError
import pytest

class MockPessoaFisicaRepository:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_fisica(self, nome_completo: str) -> PessoaFisica:
        return PessoaFisica(id=1, renda_mensal=1000, idade=20, nome_completo="Jhon", celular="14 25444 7841", email="testeemail@teste.com", categoria="Categoria A", saldo=5000)
    def sacar_dinheiro(self, quantia:float, pessoa_fisica: PessoaFisica) -> None:
        pass

class MockPessoaFisicaRepositoryError:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_fisica(self, nome_completo: str) -> PessoaFisica:
        return None
    def sacar_dinheiro(self, quantia:float, pessoa_fisica: PessoaFisica) -> None:
        pass

def test_sacar_dinheiro_pessoa_fisica() -> None:
    sacar_dinheiro_pessoa_fisica_controller = SacarDinheiroPessoaFisicaController(MockPessoaFisicaRepository())

    dados_pessoa = {
        "nome_completo": "Jhon",
        "quantia": 100
    }

    resultado = sacar_dinheiro_pessoa_fisica_controller.sacar_dinheiro(dados_pessoa)
    assert resultado["data"]["type"] == 'Pessoa Fisica'
    assert resultado["data"]["count"] == 1
    assert resultado["data"]["info"] == f'Saque de R${dados_pessoa["quantia"]} realizado com sucesso'

def test_sacar_dinheiro_pessoa_fisica_nao_encontrada() -> None:
    sacar_dinheiro_pessoa_fisica_controller = SacarDinheiroPessoaFisicaController(MockPessoaFisicaRepositoryError())

    dados_pessoa = {
        "nome_completo": "Jhon",
        "quantia": 100
    }

    with pytest.raises(HttpNotFoundError) as exc_info:
        sacar_dinheiro_pessoa_fisica_controller.sacar_dinheiro(dados_pessoa)
    
    assert str(exc_info.value) == "Pessoa Fisica não encontrada"

def test_sacar_dinheiro_pessoa_fisica_sem_nome() -> None:
    sacar_dinheiro_pessoa_fisica_controller = SacarDinheiroPessoaFisicaController(MockPessoaFisicaRepository())

    dados_pessoa = {
        "nome": "Jhon",
        "quantia": 100
    }

    with pytest.raises(HttpUnprocessableEntityError) as exc_info:
        sacar_dinheiro_pessoa_fisica_controller.sacar_dinheiro(dados_pessoa)
    
    assert "nome_completo" in str(exc_info.value)

def test_sacar_dinheiro_pessoa_fisica_sem_saldo_suficiente() -> None:
    sacar_dinheiro_pessoa_fisica_controller = SacarDinheiroPessoaFisicaController(MockPessoaFisicaRepository())

    dados_pessoa = {
        "nome_completo": "Jhon",
        "quantia": 10000
    }

    with pytest.raises(HttpBadRequestError) as exc_info:
        sacar_dinheiro_pessoa_fisica_controller.sacar_dinheiro(dados_pessoa)
    
    assert str(exc_info.value) == 'Quantia de saque excede o limite ou saldo insuficiente.'
