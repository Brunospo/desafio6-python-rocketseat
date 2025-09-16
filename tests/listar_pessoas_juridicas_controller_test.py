import sys
sys.path.append('../')

from src.controllers.listar_pessoas_juridicas_controller import ListarPessoasJuridicasController
from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica

class MockPessoaJuridicaRepository:
    def listar_pessoa_juridica(self):
        return [
            PessoaJuridica(id=1, faturamento=1000, idade=20, nome_fantasia="Jhon", celular="14 25444 7841", email_corporativo="testeemail@teste.com", categoria="Categoria A", saldo=5000),
            PessoaJuridica(id=2, faturamento=2000, idade=30, nome_fantasia="Maria", celular="14 25444 7841", email_corporativo="testeemail@teste.com", categoria="Categoria B", saldo=7000)
        ]

def test_listar_pessoas_juridicas() -> None:
    listar_pessoas_juridicas_controller = ListarPessoasJuridicasController(MockPessoaJuridicaRepository())
    resultado = listar_pessoas_juridicas_controller.listar_pessoas()
    
    resultado_esperado = {
        "data": {
                "type": "Pessoas Juridicas",
                "count": 2,
                "attributes": [
                     {
                        "id": 1, 
                        "faturamento": 1000, 
                        "idade": 20, 
                        "nome_fantasia": 'Jhon', 
                        "celular": '14 25444 7841', 
                        "email_corporativo": 'testeemail@teste.com', 
                        "categoria": 'Categoria A', 
                        "saldo": 5000
                    },
                    {
                        "id": 2, 
                        "faturamento": 2000, 
                        "idade": 30, 
                        "nome_fantasia": 'Maria', 
                        "celular": '14 25444 7841', 
                        "email_corporativo": 'testeemail@teste.com', 
                        "categoria": 'Categoria B', 
                        "saldo": 7000
                    }
                ]
            }
    }

    assert resultado == resultado_esperado
