from src.controllers.sacar_dinheiro_pessoa_fisica_controller import SacarDinheiroPessoaFisicaController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class SacarDinheiroPessoaFisicaView(ViewInterface):
    def __init__(self, controller: SacarDinheiroPessoaFisicaController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        dados_pessoa = http_request.body
        resposta = self.__controller.sacar_dinheiro(dados_pessoa)

        return HttpResponse(status_code=200, body=resposta)
    