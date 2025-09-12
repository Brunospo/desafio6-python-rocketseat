from abc import abstractmethod, ABC

class ClienteInterface(ABC):
    @abstractmethod
    def sacar_dinheiro(self, quantia: float, pessoa) -> None: 
        pass
    