from pydantic import BaseModel, Field, ValidationError
from src.erros.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError

def validador_saque_pessoa_juridica(dados: dict) -> None:
    
    class SacarDinheiroPessoaJuridicaInput(BaseModel):
        nome_fantasia: str = Field(..., min_length=3, max_length=100, pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚàèìòùÀÈÌÒÙãõÃÕâêîôûÂÊÎÔÛçÇ\s-]+$')
        quantia: float = Field(..., ge=0)

    try:
        SacarDinheiroPessoaJuridicaInput(**dados)
    except ValidationError as e:
        raise HttpUnprocessableEntityError(e.errors()) from e
    