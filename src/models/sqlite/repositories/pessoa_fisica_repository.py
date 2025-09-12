from src.models.sqlite.interfaces.cliente import ClienteInterface
from src.models.sqlite.settings.connection import DbConnectionHandler
from src.models.sqlite.entities.pessoa_fisica import PessoaFisica

class PessoaFisicaRepository(ClienteInterface):
    def __init__(self, db_connection: DbConnectionHandler) -> None:
        self.__db_connection = db_connection

    def cadastrar_pessoa_fisica(self, renda_mensal: float, idade: int, nome_completo: str, celular: str, email: str, categoria: str, saldo: float) -> None:
        with self.__db_connection as database:
            try:
                dados_pessoa_fisica = PessoaFisica(
                    renda_mensal = renda_mensal, 
                    idade = idade, 
                    nome_completo = nome_completo, 
                    celular = celular, 
                    email = email, 
                    categoria = categoria, 
                    saldo = saldo
                )

                database.session.add(dados_pessoa_fisica)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception
    
    def buscar_pessoa_fisica(self, nome_completo: str) -> PessoaFisica:
        with self.__db_connection as database:
            try:
                pessoa_fisica = database.session.query(PessoaFisica).filter_by(nome_completo = nome_completo).first()
                return pessoa_fisica
            except Exception as exception:
                database.session.rollback()
                raise exception
            
    def listar_pessoa_fisica(self) -> list:
        with self.__db_connection as database:
            try:
                lista_pessoa_fisica = database.session.query(PessoaFisica).all()
                return lista_pessoa_fisica
            except Exception as exception:
                database.session.rollback()
                raise exception
            
    def consultar_saldo(self, pessoa_fisica: PessoaFisica) -> float:
        with self.__db_connection as database:
            try:
                saldo = database.session.query(PessoaFisica).filter_by(nome_completo = pessoa_fisica.nome_completo).first().saldo
                return saldo
            except Exception as exception:
                database.session.rollback()
                raise exception

    def sacar_dinheiro(self, quantia: float, pessoa: PessoaFisica) -> None:
        with self.__db_connection as database:
            try:
                pessoa.saldo -= quantia
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception   
            