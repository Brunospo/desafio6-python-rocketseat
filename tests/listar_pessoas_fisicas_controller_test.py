import sys
sys.path.append('../')

from src.controllers.listar_pessoas_fisicas_controller import ListarPessoasFisicasController
from src.models.sqlite.entities.pessoa_fisica import PessoaFisica

class MockPessoaFisicaRepository:
    def listar_pessoa_fisica(self):
        return [
            PessoaFisica(id=1, renda_mensal=1000, idade=20, nome_completo="Jhon", celular="14 25444 7841", email="testeemail@teste.com", categoria="Categoria A", saldo=5000),
            PessoaFisica(id=2, renda_mensal=2000, idade=30, nome_completo="Maria", celular="14 25444 7841", email="testeemail@teste.com", categoria="Categoria B", saldo=7000)
        ]

def test_listar_pessoas_fisicas() -> None:
    listar_pessoas_fisicas_controller = ListarPessoasFisicasController(MockPessoaFisicaRepository())
    resultado = listar_pessoas_fisicas_controller.listar_pessoas()
    
    resultado_esperado = {
        "data": {
                "type": "Pessoas Fisicas",
                "count": 2,
                "attributes": [
                     {
                        "id": 1, 
                        "renda_mensal": 1000, 
                        "idade": 20, 
                        "nome_completo": 'Jhon', 
                        "celular": '14 25444 7841', 
                        "email": 'testeemail@teste.com', 
                        "categoria": 'Categoria A', 
                        "saldo": 5000
                    },
                    {
                        "id": 2, 
                        "renda_mensal": 2000, 
                        "idade": 30, 
                        "nome_completo": 'Maria', 
                        "celular": '14 25444 7841', 
                        "email": 'testeemail@teste.com', 
                        "categoria": 'Categoria B', 
                        "saldo": 7000
                    }
                ]
            }
    }

    assert resultado == resultado_esperado
