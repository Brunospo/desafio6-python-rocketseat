import sys
sys.path.append('../')

from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from src.controllers.realizar_extrato_pessoa_juridica_controller import RealizarExtratoPessoaJuridicaController
import pytest

class MockPessoaJuridicaRepository:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_juridica(self, nome_fantasia: str) -> PessoaJuridica:
        return PessoaJuridica(id=1, faturamento=1000, idade=20, nome_fantasia="Empresa", celular="14 25444 7841", email_corporativo="testeemail@teste.com", categoria="Categoria A", saldo=5000)

class MockPessoaJuridicaRepositoryError:
    # pylint: disable-next=unused-argument
    def buscar_pessoa_juridica(self, nome_fantasia: str) -> PessoaJuridica:
        return []
    
def test_realizar_extrato_pessoa_juridica() -> None:
    realizar_extrato_pessoa_juridica_repository = RealizarExtratoPessoaJuridicaController(MockPessoaJuridicaRepository())
    resposta = realizar_extrato_pessoa_juridica_repository.realizar_extrato(nome_pessoa='Empresa')
    
    assert resposta["data"]["type"] == 'Pessoa Juridica'
    assert resposta["data"]["count"] == 1
    assert resposta["data"]["extrato"] == {'Nome Fantasia': 'Empresa', 'Saldo': 5000, 'categoria': 'Categoria A'}

def test_realizar_extrato_pessoa_juridica_nome_errado() -> None:
    realizar_extrato_pessoa_juridica_repository = RealizarExtratoPessoaJuridicaController(MockPessoaJuridicaRepositoryError())

    with pytest.raises(Exception) as exc_info:
        realizar_extrato_pessoa_juridica_repository.realizar_extrato(nome_pessoa='Empresa')
    
    assert str(exc_info.value) == 'Pessoa Juridica não encontrada'
