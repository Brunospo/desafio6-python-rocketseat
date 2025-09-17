from src.controllers.interfaces.realizar_extrato_controller import RealizarExtratoControllerInterface
from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
from src.erros.errors_types.http_not_found import HttpNotFoundError

class RealizarExtratoPessoaFisicaController(RealizarExtratoControllerInterface):
    def __init__(self, pessoa_fisica_repository: PessoaFisicaRepository) -> None:
        self.__pessoa_fisica_repository = pessoa_fisica_repository
    
    def realizar_extrato(self, nome_pessoa:str):
        pessoa_fisica = self.__buscar_pessoa_no_banco_de_dados(nome_pessoa)

        resposta_formatada = self.__format_response(pessoa_fisica)
        return resposta_formatada
    
    def __buscar_pessoa_no_banco_de_dados(self, nome_pessoa: str) -> PessoaFisica:
        pessoa_fisica = self.__pessoa_fisica_repository.buscar_pessoa_fisica(nome_completo=nome_pessoa)

        if not pessoa_fisica:
            raise HttpNotFoundError('Pessoa Fisica não encontrada')
        
        return pessoa_fisica
    
    def __format_response(self, pessoa_fisica: PessoaFisica) -> dict:
        return{
            "data": {
                "type": "Pessoa Fisica",
                "count": 1,
                "extrato": {
                    "Nome": pessoa_fisica.nome_completo,
                    "Saldo": pessoa_fisica.saldo,
                    "categoria": pessoa_fisica.categoria,
                }
            }
        }
    