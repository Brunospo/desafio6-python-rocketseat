from pydantic import BaseModel, EmailStr, Field, ValidationError
from src.erros.errors_types.http_unprocessable_entity import HttpUnprocessableEntityError

def validador_pessoa_fisica(dados: dict) -> None:
    
    class PessoaFisicaInput(BaseModel):
        renda_mensal: float = Field(..., gt=0, description="Renda mensal deve ser maior que zero")
        idade: int = Field(..., ge=18, le=120, description="Idade entre 18 e 120 anos")
        nome_completo: str = Field(..., min_length=3, max_length=100, pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚàèìòùÀÈÌÒÙãõÃÕâêîôûÂÊÎÔÛçÇ\s-]+$')
        celular: str = Field(..., min_length=10, max_length=15)
        email: EmailStr
        categoria: str = Field(..., pattern="^Categoria [A-C]$", description="Categoria deve ser A, B ou C")
        saldo: float = Field(..., ge=0)

    try:
        PessoaFisicaInput(**dados)
    except ValidationError as e:
        raise HttpUnprocessableEntityError(e.errors()) from e
    