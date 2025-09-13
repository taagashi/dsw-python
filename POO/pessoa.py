class Pessoa:
    def __init__(self, nome: str, idade: int, email: str):
        if(self._idadeInvalida(idade)):
            return
        self.__nome = nome
        self.__idade = idade
        self.__email = email


    def _idadeInvalida(self, idade: int):
        return (idade <= 0)
    
    def getNome(self):
        return self.__nome
    
    def getIdade(self):
        return self.__idade
    
    def getEmail(self):
        return self.__email
    
    def __str__(self):
        return f'nome: {self.__nome} | idade: {self.__idade} | email: {self.__email}'
    
if (__name__ == '__main__'):
    thaua = Pessoa('thaua', 19, 'tagashi.dev@gmail.com')
    maicon = Pessoa('maicon', 25, 'maicon.dev@gmail.com')
    vanessa = Pessoa('vanessa', 20, 'vanessa@gmail.com')

    print(thaua)
    print(maicon)
    print(vanessa)

        