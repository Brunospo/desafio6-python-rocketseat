from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
from src.models.sqlite.entities.pessoa_fisica import PessoaFisica
from src.controllers.interfaces.listar_pessoas_controller import ListarPessoasControllerInterface

class ListarPessoasFisicasController(ListarPessoasControllerInterface):
    def __init__(self, pessoa_fisica_repository: PessoaFisicaRepository) -> None:
        self.__pessoa_fisica_repository = pessoa_fisica_repository
    
    def listar_pessoas(self) -> dict:
        resposta = self.__buscar_pessoas_no_bd()

        resposta_formatada = self.__formatar_resposta(resposta)
        return resposta_formatada

    def __buscar_pessoas_no_bd(self) -> list[PessoaFisica]:
        resultado_busca = self.__pessoa_fisica_repository.listar_pessoa_fisica()
        return resultado_busca

    def __formatar_resposta(self, lista_pessoas: list[PessoaFisica]) -> dict:
        lista_pessoas_formatadas = []

        for pessoa in lista_pessoas:
            lista_pessoas_formatadas.append({
                "id": pessoa.id, 
                "renda_mensal": pessoa.renda_mensal, 
                "idade": pessoa.idade, 
                "nome_completo": pessoa.nome_completo, 
                "celular": pessoa.celular, 
                "email": pessoa.email, 
                "categoria": pessoa.categoria, 
                "saldo": pessoa.saldo
                })

        return{
            "data": {
                "type": "Pessoas Fisicas",
                "count": len(lista_pessoas_formatadas),
                "attributes": lista_pessoas_formatadas
            }
        } 
    