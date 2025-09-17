from src.controllers.realizar_extrato_pessoa_juridica_controller import RealizarExtratoPessoaJuridicaController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class RealizarExtratoPessoaJuridicaView(ViewInterface):
    def __init__(self, controller: RealizarExtratoPessoaJuridicaController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        nome_pessoa = http_request.param["nome_fantasia"]
        resposta = self.__controller.realizar_extrato(nome_pessoa)

        return HttpResponse(status_code=200, body=resposta)
    