from src.controllers.interfaces.sacar_dinheiro_controller import SacarDinheiroControllerInterface
from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from src.validators.sacar_dinheiro_pessoa_juridica_validator import validador_saque_pessoa_juridica
from src.erros.errors_types.http_not_found import HttpNotFoundError
from src.erros.errors_types.http_bad_request import HttpBadRequestError

class SacarDinheiroPessoaJuridicaController(SacarDinheiroControllerInterface):
    def __init__(self, pessoa_juridica_repository:PessoaJuridicaRepository) -> None:
        self.__pessoa_juridica_repository = pessoa_juridica_repository

    def sacar_dinheiro(self, dados_pessoa: dict) -> dict:
        self.__validar_campos(dados_pessoa)

        nome_fantasia = dados_pessoa['nome_fantasia']
        quantia = dados_pessoa['quantia']        
        
        pessoa_juridica = self.__buscar_pessoa_no_banco_de_dados(nome_fantasia)
        saldo = pessoa_juridica.saldo
        self.__verificar_saldo_e_limite(saldo, quantia)
        self.__subtrair_saldo_no_banco_de_dados(quantia, pessoa_juridica)

        resposta_formatada = self.__format_response(quantia)
        return resposta_formatada

    def __buscar_pessoa_no_banco_de_dados(self, nome_fantasia: str) -> PessoaJuridica:
        pessoa_juridica = self.__pessoa_juridica_repository.buscar_pessoa_juridica(nome_fantasia)

        if not pessoa_juridica:
            raise HttpNotFoundError('Pessoa juridica não encontrada')
        
        return pessoa_juridica
    
    def __validar_campos(self, dados_pessoa: dict) -> None:
        validador_saque_pessoa_juridica(dados_pessoa)
    
    def __verificar_saldo_e_limite(self, saldo: float, quantia: float) -> None:
        limite_saque_pessoa_juridica = 10000

        if quantia > limite_saque_pessoa_juridica or quantia > saldo:
            raise HttpBadRequestError('Quantia de saque excede o limite ou saldo insuficiente.')
    
    def __subtrair_saldo_no_banco_de_dados(self, quantia: float, pessoa_juridica: PessoaJuridica) -> None:
        self.__pessoa_juridica_repository.sacar_dinheiro(quantia, pessoa_juridica)
    
    def __format_response(self, quantia: float) -> dict:
        return{
            "data": {
                "type": "Pessoa Juridica",
                "count": 1,
                "info": f"Saque de R${quantia} realizado com sucesso"
            }
        }
    