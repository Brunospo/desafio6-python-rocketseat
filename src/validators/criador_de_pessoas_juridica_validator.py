from pydantic import BaseModel, EmailStr, Field, ValidationError
from src.erros.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError

def validador_pessoa_juridica(dados: dict) -> None:
    
    class PessoaJuridicaInput(BaseModel):
        faturamento: float = Field(..., gt=0, description="Faturamento deve ser maior que zero")
        idade: int = Field(..., ge=0)
        nome_fantasia: str = Field(..., min_length=3, max_length=100, pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚàèìòùÀÈÌÒÙãõÃÕâêîôûÂÊÎÔÛçÇ\s-]+$')
        celular: str = Field(..., min_length=10, max_length=15)
        email_corporativo: EmailStr
        categoria: str = Field(..., pattern="^Categoria [A-C]$", description="Categoria deve ser A, B ou C")
        saldo: float = Field(..., ge=0)

    try:
        PessoaJuridicaInput(**dados)
    except ValidationError as e:
        raise HttpUnprocessableEntityError(e.errors()) from e
    