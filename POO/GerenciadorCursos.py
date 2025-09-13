from Curso import Curso

class CourseManager:
    def __init__(self):
        self.__courses = []
        
    def addCourse(self, name: str):
        self.__courses.append(Curso(name))

    def addStudentInCourse(self, courseName: str, studentName:str, studentAge:int, studentEmail:str, studentRegistration:int):
        if len(self.__courses) <= 0:
            print('ainda nao existe nenhum curso registrado')

        for course in self.__courses:
            course.getName()
            if(course.getName() == courseName):
                course.addStudent(studentName, studentAge, studentEmail, studentRegistration)
                print(f'{studentName} foi adicionado para o curso {courseName}')
                return
        print(f'esse curso nao foi encontrado')


    def listStudentByCourse(self, courseName):
        for course in self.__courses:
            if(course.getName() == courseName):
                course.listStudents()
                return
        print(f'esse curso nao foi encontrado')
        

    def listCourses(self):
        if (len(self.__courses) <= 0):
            print('ainda nao existe nenhum curso registrado')
            
        for course in self.__courses:
            print(course)
                
            
if(__name__ == '__main__'):
    courseManager = CourseManager()
    while(True):
        print("Bem vindo(a) ao painel de gerenciamento de cursos")
        print('1. Adicionar curso')
        print('2. Adicionar adicionar aluno para curso')
        print('3. Listar alunos por curso')
        print('4. Listar cursos')

        choise = int(input('insira o numero: '))

        match choise:
            case 1: 
                courseName = input('digite o nome do curso: ')
                courseManager.addCourse(courseName)

            case 2:
                studentName = input('digite o nome do aluno: ')
                studentAge = int(input('digite a idade do aluno: '))
                studentEmail = input('digite o email do aluno: ')
                studentRegistration = int(input('digite a matricula do aluno: '))
                courseName = input('digite o nome do curso para adicionar o aluno: ')
                courseManager.addStudentInCourse(courseName, studentName, studentAge, studentEmail, studentRegistration)


            case 3:
                courseName = input('digite o nome do curso para listar alunos: ')
                courseManager.listStudentByCourse(courseName)


            case 4:
                courseManager.listCourses()

