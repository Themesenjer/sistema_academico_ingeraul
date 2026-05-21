from domain.exceptions import (
    StudentNotFoundException,
    InvalidGradeException
)

class AcademicService:

    def __init__(self, repository, notifier):
        self.repository = repository
        self.notifier = notifier

    def registrar_nota(self, id_estudiante, materia, nota):

        if nota < 0 or nota > 10:
            raise InvalidGradeException("Nota inválida")

        student = self.repository.get_student(id_estudiante)

        if not student:
            raise StudentNotFoundException("Estudiante no encontrado")

        mensaje = f"Su nota en {materia} es {nota}"

        self.notifier.send(student.correo, mensaje)

        print("Nota registrada correctamente")