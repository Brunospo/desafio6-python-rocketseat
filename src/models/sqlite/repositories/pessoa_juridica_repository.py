from src.models.sqlite.interfaces.cliente import ClienteInterface
from src.models.sqlite.settings.connection import DbConnectionHandler
from src.models.sqlite.entities.pessoa_juridica import PessoaJuridica

class PessoaJuridicaRepository(ClienteInterface):
    def __init__(self, db_connection: DbConnectionHandler) -> None:
        self.__db_connection = db_connection

    def cadastrar_pessoa_juridica(self, faturamento: float, idade: int, nome_fantasia: str, celular: str, email_corporativo: str, categoria: str, saldo: float) -> None:
        with self.__db_connection as database:
            try:
                dados_pessoa_juridica = PessoaJuridica(
                    faturamento = faturamento, 
                    idade = idade, 
                    nome_fantasia = nome_fantasia, 
                    celular = celular, 
                    email_corporativo = email_corporativo, 
                    categoria = categoria, 
                    saldo = saldo
                )

                database.session.add(dados_pessoa_juridica)
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception
    
    def buscar_pessoa_juridica(self, nome_fantasia: str) -> PessoaJuridica:
        with self.__db_connection as database:
            try:
                pessoa_juridica = database.session.query(PessoaJuridica).filter_by(nome_fantasia = nome_fantasia).first()
                return pessoa_juridica
            except Exception as exception:
                database.session.rollback()
                raise exception
            
    def listar_pessoa_juridica(self) -> list:
        with self.__db_connection as database:
            try:
                lista_pessoa_juridica = database.session.query(PessoaJuridica).all()
                return lista_pessoa_juridica
            except Exception as exception:
                database.session.rollback()
                raise exception
            
    def consultar_saldo(self, pessoa_juridica: PessoaJuridica) -> float:
        with self.__db_connection as database:
            try:
                saldo = database.session.query(PessoaJuridica).filter_by(nome_fantasia = pessoa_juridica.nome_fantasia).first().saldo
                return saldo
            except Exception as exception:
                database.session.rollback()
                raise exception

    def sacar_dinheiro(self, quantia: float, pessoa: PessoaJuridica) -> None:
        with self.__db_connection as database:
            try:
                pessoa.saldo -= quantia
                database.session.commit()
            except Exception as exception:
                database.session.rollback()
                raise exception   
            