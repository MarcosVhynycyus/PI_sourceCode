from model.database.classDatabase import Database

class Usuario:
    def __init__(self, licenca, login, senha):
        self.__licenca = licenca
        self.__login = login
        self.__senha = senha

    def validarLogin(self):
        pass

    def validarSenha(self):
        pass

    def getLicenca(self):
        return self.__licenca

    def getLogin(self):
        return self.__login

    def getSenha(self):
        return self.__senha    