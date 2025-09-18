from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
from src.controllers.sacar_dinheiro_pessoa_fisica_controller import SacarDinheiroPessoaFisicaController
from src.views.sacar_dinheiro_pesoa_fisica_view import SacarDinheiroPessoaFisicaView

def sacar_dinheiro_pessoa_fisica_composer() -> SacarDinheiroPessoaFisicaView:
    model = PessoaFisicaRepository(db_connection_handler)
    controller = SacarDinheiroPessoaFisicaController(model)
    view = SacarDinheiroPessoaFisicaView(controller)

    return view
