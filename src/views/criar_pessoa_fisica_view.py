from src.controllers.criar_pessoa_fisica_controller import CriarPessoaFisicaController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class CriarPessoaFisicaView(ViewInterface):
    def __init__(self, controller: CriarPessoaFisicaController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        dados_pessoa = http_request.body
        resposta = self.__controller.criar_pessoa(dados_pessoa)

        return HttpResponse(status_code=201, body=resposta)
    