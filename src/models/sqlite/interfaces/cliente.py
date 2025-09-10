from abc import abstractmethod, ABC

class ClienteInterface(ABC):
    @abstractmethod
    def sacar_dinheiro(self, quantia: float, nome_pessoa: str) -> None: 
        pass
    
    @abstractmethod
    def realizar_extrato(self, nome_pessoa: str) -> float: 
        pass
    