from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica
from src.controllers.interfaces.listar_pessoas_controller import ListarPessoasControllerInterface

class ListarPessoasJuridicasController(ListarPessoasControllerInterface):
    def __init__(self, pessoa_juridica_repository: PessoaJuridicaRepository) -> None:
        self.__pessoa_juridica_repository = pessoa_juridica_repository
    
    def listar_pessoas(self) -> dict:
        resposta = self.__buscar_pessoas_no_bd()

        resposta_formatada = self.__formatar_resposta(resposta)
        return resposta_formatada

    def __buscar_pessoas_no_bd(self) -> list[PessoaJuridica]:
        resultado_busca = self.__pessoa_juridica_repository.listar_pessoa_juridica()
        return resultado_busca

    def __formatar_resposta(self, lista_pessoas: list[PessoaJuridica]) -> dict:
        lista_pessoas_formatadas = []

        for pessoa in lista_pessoas:
            lista_pessoas_formatadas.append({
                "id": pessoa.id, 
                "faturamento": pessoa.faturamento, 
                "idade": pessoa.idade, 
                "nome_fantasia": pessoa.nome_fantasia, 
                "celular": pessoa.celular, 
                "email_corporativo": pessoa.email_corporativo, 
                "categoria": pessoa.categoria, 
                "saldo": pessoa.saldo
                })

        return{
            "data": {
                "type": "Pessoas Juridicas",
                "count": len(lista_pessoas_formatadas),
                "attributes": lista_pessoas_formatadas
            }
        } 
    