from pessoa import Pessoa

class Aluno(Pessoa):
    def __init__(self, nome:str, idade:int, email:str, matricula:int, curso:str):
        if(self._idadeInvalida(idade)):
            return
        super().__init__(nome, idade, email)
        
        self.__matricula = matricula
        self.__curso = curso

    def __str__(self):
        return f'nome: {super().getNome()} | idade: {super().getIdade()} | email: {super().getEmail()} | matricula: {self.__matricula} | curso: {self.__curso}'
    

if (__name__ == '__main__'):
    thaua = Aluno('thaua', 19, 'tagashi.dev@gmail.com', 2012312330, 'ADS')
    print(thaua)
        
        