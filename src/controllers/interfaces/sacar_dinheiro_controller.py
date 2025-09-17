from abc import ABC, abstractmethod

class SacarDinheiroControllerInterface(ABC):
    @abstractmethod
    def sacar_dinheiro(self, dados_pessoa: dict) -> list:
        pass
    