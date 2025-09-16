from abc import ABC, abstractmethod

class ListarPessoasControllerInterface(ABC):
    @abstractmethod
    def listar_pessoas(self) -> list:
        pass
    