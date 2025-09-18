from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
from src.controllers.sacar_dinheiro_pessoa_juridica_controller import SacarDinheiroPessoaJuridicaController
from src.views.sacar_dinheiro_pesoa_juridica_view import SacarDinheiroPessoaJuridicaView

def sacar_dinheiro_pessoa_juridica_composer() -> SacarDinheiroPessoaJuridicaView:
    model = PessoaJuridicaRepository(db_connection_handler)
    controller = SacarDinheiroPessoaJuridicaController(model)
    view = SacarDinheiroPessoaJuridicaView(controller)

    return view
