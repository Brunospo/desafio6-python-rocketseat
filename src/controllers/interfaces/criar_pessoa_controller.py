from abc import ABC, abstractmethod

class CriarPessoaControllerInterface(ABC):
    @abstractmethod
    def criar_pessoa(self, dados_pessoa: dict) -> dict:
        pass
    