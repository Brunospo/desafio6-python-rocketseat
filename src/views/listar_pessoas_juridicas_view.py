from src.controllers.listar_pessoas_juridicas_controller import ListarPessoasJuridicasController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class ListarPessoasJuridicasView(ViewInterface):
    def __init__(self, controller: ListarPessoasJuridicasController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        resposta = self.__controller.listar_pessoas()

        return HttpResponse(status_code=200, body=resposta)
    