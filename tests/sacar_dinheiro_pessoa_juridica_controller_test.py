import sys
sys.path.append('../')

from src.controllers.sacar_dinheiro_pessoa_juridica_controller import SacarDinheiroPessoaJuridicaController
from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from src.erros.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError
from src.erros.errors_types.http_bad_request import HttpBadRequestError
from src.erros.errors_types.http_not_found import HttpNotFoundError
import pytest

class MockPessoaJuridicaRepository:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_juridica(self, nome_fantasia: str) -> PessoaJuridica:
        return PessoaJuridica(id=1, faturamento=100000, idade=20, nome_fantasia="Empresa", celular="14 25444 7841", email_corporativo="testeemail@teste.com", categoria="Categoria A", saldo=50000)
    def sacar_dinheiro(self, quantia:float, pessoa_juridica: PessoaJuridica) -> None:
        pass

class MockPessoaJuridicaRepositoryError:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_juridica(self, nome_fantasia: str) -> PessoaJuridica:
        return None
    def sacar_dinheiro(self, quantia:float, pessoa_juridica: PessoaJuridica) -> None:
        pass

def test_sacar_dinheiro_pessoa_juridica() -> None:
    sacar_dinheiro_pessoa_juridica_controller = SacarDinheiroPessoaJuridicaController(MockPessoaJuridicaRepository())

    dados_pessoa = {
        "nome_fantasia": "Empresa",
        "quantia": 1000
    }

    resultado = sacar_dinheiro_pessoa_juridica_controller.sacar_dinheiro(dados_pessoa)
    assert resultado["data"]["type"] == 'Pessoa Juridica'
    assert resultado["data"]["count"] == 1
    assert resultado["data"]["info"] == f'Saque de R${dados_pessoa["quantia"]} realizado com sucesso'

def test_sacar_dinheiro_pessoa_juridica_nao_encontrada() -> None:
    sacar_dinheiro_pessoa_juridica_controller = SacarDinheiroPessoaJuridicaController(MockPessoaJuridicaRepositoryError())

    dados_pessoa = {
        "nome_fantasia": "Empresa",
        "quantia": 100
    }

    with pytest.raises(HttpNotFoundError) as exc_info:
        sacar_dinheiro_pessoa_juridica_controller.sacar_dinheiro(dados_pessoa)
    
    assert str(exc_info.value) == "Pessoa juridica não encontrada"

def test_sacar_dinheiro_pessoa_juridica_sem_nome() -> None:
    sacar_dinheiro_pessoa_juridica_controller = SacarDinheiroPessoaJuridicaController(MockPessoaJuridicaRepository())

    dados_pessoa = {
        "nome": "Empresa",
        "quantia": 100
    }

    with pytest.raises(HttpUnprocessableEntityError) as exc_info:
        sacar_dinheiro_pessoa_juridica_controller.sacar_dinheiro(dados_pessoa)
    
    assert "nome_fantasia" in str(exc_info.value)

def test_sacar_dinheiro_pessoa_juridica_sem_saldo_suficiente() -> None:
    sacar_dinheiro_pessoa_juridica_controller = SacarDinheiroPessoaJuridicaController(MockPessoaJuridicaRepository())

    dados_pessoa = {
        "nome_fantasia": "Empresa",
        "quantia": 1000000
    }

    with pytest.raises(HttpBadRequestError) as exc_info:
        sacar_dinheiro_pessoa_juridica_controller.sacar_dinheiro(dados_pessoa)
    
    assert str(exc_info.value) == 'Quantia de saque excede o limite ou saldo insuficiente.'
