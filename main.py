import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from infrastructure.persistence import JsonStudentRepository
from infrastructure.notifications import EmailNotificationService
from application.services import AcademicService
from domain.entities import Student


def main():

    repository = JsonStudentRepository()
    notifier = EmailNotificationService()

    service = AcademicService(repository, notifier)

    # Crear estudiante
    student = Student(
        student_id="1725567890",
        nombre="Juan Perez",
        tipo="Regular",
        correo="juan@yavirac.edu.ec"
    )

    # GUARDAR estudiante
    repository.save_student(student)

    print(" Estudiante guardado")

    # Registrar nota
    service.registrar_nota(
        id_estudiante="1725567890",
        materia="Programacion",
        nota=9.5
    )


if __name__ == "__main__":
    main()