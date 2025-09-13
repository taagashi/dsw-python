from aluno import Aluno

class Curso:
    def __init__(self, name):
        self.__name = name
        self.__students = []

    def addStudent(self, nome:str, idade:int, email:str, matricula:int):
        self.__students.append(Aluno(nome, idade, email, matricula, self.__name))

    def listStudents(self):
        for student in self.__students:
            print(student)

    def getName(self):
        return self.__name


    def __str__(self):
        return f'curso: {self.__name} | quantidade de alunos: {len(self.__students)}'
    
def addAndListStudents():
    matematica = Curso('matematica')
    matematica.addStudent('thaua', 19, 'tagashi.dev@gmail.com', 1029323)
    matematica.addStudent('marcos', 19, 'marcos@gmail.com', 141233)
    matematica.addStudent('joao', 98, 'joaogmail.com', 455322)

    matematica.listStudents()



if(__name__ == '__main__'):
    addAndListStudents()