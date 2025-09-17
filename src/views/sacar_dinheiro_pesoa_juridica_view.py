from src.controllers.sacar_dinheiro_pessoa_juridica_controller import SacarDinheiroPessoaJuridicaController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class SacarDinheiroPessoaJuridicaView(ViewInterface):
    def __init__(self, controller: SacarDinheiroPessoaJuridicaController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        dados_pessoa = http_request.body
        resposta = self.__controller.sacar_dinheiro(dados_pessoa)

        return HttpResponse(status_code=200, body=resposta)
    