from src.controllers.listar_pessoas_fisicas_controller import ListarPessoasFisicasController
from .interfaces.view_interface import ViewInterface
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class ListarPessoasFisicasView(ViewInterface):
    def __init__(self, controller: ListarPessoasFisicasController) -> None:
        self.__controller = controller
    
    def handle(self, http_request: HttpRequest) -> HttpResponse:
        resposta = self.__controller.listar_pessoas()

        return HttpResponse(status_code=200, body=resposta)
    