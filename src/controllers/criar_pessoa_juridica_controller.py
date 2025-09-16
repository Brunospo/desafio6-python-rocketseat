from src.controllers.interfaces.criar_pessoa_controller import CriarPessoaControllerInterface
from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
from src.validators.criador_de_pessoas_juridica_validator import validador_pessoa_juridica

class CriarPessoaJuridicaController(CriarPessoaControllerInterface):
    def __init__(self, pessoa_juridica_repository: PessoaJuridicaRepository) -> None:
        self.__pessoa_juridica_repository = pessoa_juridica_repository

    def criar_pessoa(self, dados_pessoa: dict) -> dict:
        faturamento = dados_pessoa['faturamento']
        idade = dados_pessoa['idade']
        nome_fantasia = dados_pessoa['nome_fantasia']
        celular = dados_pessoa['celular']
        email_corporativo = dados_pessoa['email_corporativo']
        categoria = dados_pessoa['categoria']
        saldo = dados_pessoa['saldo']

        self.__verificar_campos(dados_pessoa)
        self.__inserir_pessoa_no_banco_de_dados(faturamento, idade, nome_fantasia, celular, email_corporativo, categoria, saldo)

        formated_response = self.__format_response(dados_pessoa)
        return formated_response

    def __inserir_pessoa_no_banco_de_dados(self, faturamento: float, idade: int, nome_fantasia: str, celular: str, email_corporativo: str, categoria: str, saldo: float) -> None:
        self.__pessoa_juridica_repository.cadastrar_pessoa_juridica(faturamento, idade, nome_fantasia, celular, email_corporativo, categoria, saldo)

    def __verificar_campos(self, dados_pessoa_juridica: dict) -> None:
        validador_pessoa_juridica(dados_pessoa_juridica)

    def __format_response(self, dados_pessoa: dict) -> dict:
        return{
            "data": {
                "type": "Pessoa Juridica",
                "count": 1,
                "attributes": dados_pessoa
            }
        }
       