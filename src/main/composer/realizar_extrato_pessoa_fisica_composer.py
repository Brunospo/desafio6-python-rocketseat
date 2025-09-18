from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pessoa_fisica_repository import PessoaFisicaRepository
from src.controllers.realizar_extrato_pessoa_fisica_controller import RealizarExtratoPessoaFisicaController
from src.views.realizar_extrato_pesoa_fisica_view import RealizarExtratoPessoaFisicaView

def realizar_extrato_pessoa_fisica_composer() -> RealizarExtratoPessoaFisicaView:
    model = PessoaFisicaRepository(db_connection_handler)
    controller = RealizarExtratoPessoaFisicaController(model)
    view = RealizarExtratoPessoaFisicaView(controller)

    return view
