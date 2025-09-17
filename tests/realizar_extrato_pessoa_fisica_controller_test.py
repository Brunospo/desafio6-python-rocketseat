import sys
sys.path.append('../')

from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from src.controllers.realizar_extrato_pessoa_fisica_controller import RealizarExtratoPessoaFisicaController
import pytest

class MockPessoaFisicaRepository:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_fisica(self, nome_completo: str) -> PessoaFisica:
        return PessoaFisica(id=1, renda_mensal=1000, idade=20, nome_completo="Jhon", celular="14 25444 7841", email="testeemail@teste.com", categoria="Categoria A", saldo=5000)

class MockPessoaFisicaRepositoryError:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_fisica(self, nome_completo: str) -> PessoaFisica:
        return []
    
def test_realizar_extrato_pessoa_fisica() -> None:
    realizar_extrato_pessoa_fisica_repository = RealizarExtratoPessoaFisicaController(MockPessoaFisicaRepository())
    resposta = realizar_extrato_pessoa_fisica_repository.realizar_extrato(nome_pessoa='Jhon')
    
    assert resposta["data"]["type"] == 'Pessoa Fisica'
    assert resposta["data"]["count"] == 1
    assert resposta["data"]["extrato"] == {'Nome': 'Jhon', 'Saldo': 5000, 'categoria': 'Categoria A'}

def test_realizar_extrato_pessoa_fisica_nome_errado() -> None:
    realizar_extrato_pessoa_fisica_repository = RealizarExtratoPessoaFisicaController(MockPessoaFisicaRepositoryError())

    with pytest.raises(Exception) as exc_info:
        realizar_extrato_pessoa_fisica_repository.realizar_extrato(nome_pessoa='Jhon')
    
    assert str(exc_info.value) == 'Pessoa Fisica não encontrada'
