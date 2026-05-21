class Student:

    def __init__(self, student_id, nombre, tipo, correo):
        self.student_id = student_id
        self.nombre = nombre
        self.tipo = tipo
        self.correo = correo
        self.pagado = False


class Grade:

    def __init__(self, materia, nota):
        self.materia = materia
        self.nota = nota