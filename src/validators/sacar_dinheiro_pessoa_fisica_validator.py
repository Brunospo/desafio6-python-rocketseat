from pydantic import BaseModel, Field, ValidationError

def validador_saque_pessoa_fisica(dados: dict) -> None:
    
    class SacarDinheiroPessoaFisicaInput(BaseModel):
        nome_completo: str = Field(..., min_length=3, max_length=100, pattern = r'^[a-zA-ZáéíóúÁÉÍÓÚàèìòùÀÈÌÒÙãõÃÕâêîôûÂÊÎÔÛçÇ\s-]+$')
        quantia: float = Field(..., ge=0)

    try:
        SacarDinheiroPessoaFisicaInput(**dados)
    except ValidationError as e:
        raise e
    