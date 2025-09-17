from src.controllers.interfaces.sacar_dinheiro_controller import SacarDinheiroControllerInterface
from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from src.validators.sacar_dinheiro_pessoa_fisica_validator import validador_saque_pessoa_fisica
from src.erros.errors_types.http_not_found import HttpNotFoundError
from src.erros.errors_types.http_bad_request import HttpBadRequestError

class SacarDinheiroPessoaFisicaController(SacarDinheiroControllerInterface):
    def __init__(self, pessoa_fisica_repository:PessoaFisicaRepository) -> None:
        self.__pessoa_fisica_repository = pessoa_fisica_repository

    def sacar_dinheiro(self, dados_pessoa: dict) -> dict:
        self.__validar_campos(dados_pessoa)

        nome_completo = dados_pessoa['nome_completo']
        quantia = dados_pessoa['quantia']        
        
        pessoa_fisica = self.__buscar_pessoa_no_banco_de_dados(nome_completo)
        saldo = pessoa_fisica.saldo
        self.__verificar_saldo_e_limite(saldo, quantia)
        self.__subtrair_saldo_no_banco_de_dados(quantia, pessoa_fisica)

        resposta_formatada = self.__format_response(quantia)
        return resposta_formatada

    def __buscar_pessoa_no_banco_de_dados(self, nome_completo: str) -> PessoaFisica:
        pessoa_fisica = self.__pessoa_fisica_repository.buscar_pessoa_fisica(nome_completo)

        if not pessoa_fisica:
            raise HttpNotFoundError('Pessoa Fisica não encontrada')
        
        return pessoa_fisica
    
    def __validar_campos(self, dados_pessoa: dict) -> None:
        validador_saque_pessoa_fisica(dados_pessoa)
    
    def __verificar_saldo_e_limite(self, saldo: float, quantia: float) -> None:
        limite_saque_pessoa_fisica = 1000

        if quantia > limite_saque_pessoa_fisica or quantia > saldo:
            raise HttpBadRequestError('Quantia de saque excede o limite ou saldo insuficiente.')
    
    def __subtrair_saldo_no_banco_de_dados(self, quantia: float, pessoa_fisica: PessoaFisica) -> None:
        self.__pessoa_fisica_repository.sacar_dinheiro(quantia, pessoa_fisica)
    
    def __format_response(self, quantia: float) -> dict:
        return{
            "data": {
                "type": "Pessoa Fisica",
                "count": 1,
                "info": f"Saque de R${quantia} realizado com sucesso"
            }
        }
    