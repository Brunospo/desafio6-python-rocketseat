from src.controllers.criar_pessoa_juridica_controller import CriarPessoaJuridicaController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class CriarPessoaJuridicaView(ViewInterface):
    def __init__(self, controller: CriarPessoaJuridicaController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        dados_pessoa = http_request.body
        resposta = self.__controller.criar_pessoa(dados_pessoa)

        return HttpResponse(status_code=201, body=resposta)
    