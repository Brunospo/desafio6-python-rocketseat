from src.controllers.interfaces.criar_pessoa_controller import CriarPessoaControllerInterface
from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
from src.validators.criador_de_pessoas_fisica_validator import validador_pessoa_fisica

class CriarPessoaFisicaController(CriarPessoaControllerInterface):
    def __init__(self, pessoa_fisica_repository: PessoaFisicaRepository) -> None:
        self.__pessoa_fisica_repository = pessoa_fisica_repository

    def criar_pessoa(self, dados_pessoa: dict) -> dict:
        renda_mensal = dados_pessoa['renda_mensal']
        idade = dados_pessoa['idade']
        nome_completo = dados_pessoa['nome_completo']
        celular = dados_pessoa['celular']
        email = dados_pessoa['email']
        categoria = dados_pessoa['categoria']
        saldo = dados_pessoa['saldo']

        self.__verificar_campos(dados_pessoa)
        self.__inserir_pessoa_no_banco_de_dados(renda_mensal, idade, nome_completo, celular, email, categoria, saldo)

        formated_response = self.__format_response(dados_pessoa)
        return formated_response

    def __inserir_pessoa_no_banco_de_dados(self, renda_mensal: float, idade: int, nome_completo: str, celular: str, email: str, categoria: str, saldo: float) -> None:
        self.__pessoa_fisica_repository.cadastrar_pessoa_fisica(renda_mensal, idade, nome_completo, celular, email, categoria, saldo)

    def __verificar_campos(self, dados_pessoa_fisica: dict) -> None:
        validador_pessoa_fisica(dados_pessoa_fisica)

    def __format_response(self, dados_pessoa: dict) -> dict:
        return{
            "data": {
                "type": "Pessoa Fisica",
                "count": 1,
                "attributes": dados_pessoa
            }
        }
       