class Usuario:
    def __init__(self, login, senha):
        self.__login = login
        # forma de armazenar a senha no encapsulamento de forma segura
        self.__senha = self.__hash_senha(senha)

    def __hash_senha(self, senha):
        import hashlib
        # Hash da senha que utiliza o algoritmo SHA-256 para retornar a senha
        return hashlib.sha256(senha.encode()).hexdigest()
