from src.controllers.realizar_extrato_pessoa_fisica_controller import RealizarExtratoPessoaFisicaController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class RealizarExtratoPessoaFisicaView(ViewInterface):
    def __init__(self, controller: RealizarExtratoPessoaFisicaController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        nome_pessoa = http_request.param["nome_completo"]
        resposta = self.__controller.realizar_extrato(nome_pessoa)

        return HttpResponse(status_code=200, body=resposta)
    