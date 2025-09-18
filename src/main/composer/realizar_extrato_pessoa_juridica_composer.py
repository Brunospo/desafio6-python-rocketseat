from src.models.sqlite.settings.connection import db_connection_handler
from src.models.sqlite.repositories.pessoa_juridica_repository import PessoaJuridicaRepository
from src.controllers.realizar_extrato_pessoa_juridica_controller import RealizarExtratoPessoaJuridicaController
from src.views.realizar_extrato_pesoa_juridica_view import RealizarExtratoPessoaJuridicaView

def realizar_extrato_pessoa_juridica_composer() -> RealizarExtratoPessoaJuridicaView:
    model = PessoaJuridicaRepository(db_connection_handler)
    controller = RealizarExtratoPessoaJuridicaController(model)
    view = RealizarExtratoPessoaJuridicaView(controller)

    return view
