from src.controllers.interfaces.realizar_extrato_controller import RealizarExtratoControllerInterface
from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
from src.erros.errors_types.http_not_found import HttpNotFoundError

class RealizarExtratoPessoaJuridicaController(RealizarExtratoControllerInterface):
    def __init__(self, pessoa_juridica_repository: PessoaJuridicaRepository) -> None:
        self.__pessoa_juridica_repository = pessoa_juridica_repository
    
    def realizar_extrato(self, nome_pessoa:str):
        pessoa_juridica = self.__buscar_pessoa_no_banco_de_dados(nome_pessoa)

        resposta_formatada = self.__format_response(pessoa_juridica)
        return resposta_formatada
    
    def __buscar_pessoa_no_banco_de_dados(self, nome_pessoa: str) -> PessoaJuridica:
        pessoa_juridica = self.__pessoa_juridica_repository.buscar_pessoa_juridica(nome_fantasia=nome_pessoa)

        if not pessoa_juridica:
            raise HttpNotFoundError('Pessoa Juridica não encontrada')
        
        return pessoa_juridica
    
    def __format_response(self, pessoa_juridica: PessoaJuridica) -> dict:
        return{
            "data": {
                "type": "Pessoa Juridica",
                "count": 1,
                "extrato": {
                    "Nome Fantasia": pessoa_juridica.nome_fantasia,
                    "Saldo": pessoa_juridica.saldo,
                    "categoria": pessoa_juridica.categoria,
                }
            }
        }
    