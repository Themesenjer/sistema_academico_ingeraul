import json
import os

from domain.interfaces import StudentRepository
from domain.entities import Student

DATABASE_FILE = "data/dump_sistema.json"


class JsonStudentRepository(StudentRepository):

    def __init__(self):

        os.makedirs("data", exist_ok=True)

        if not os.path.exists(DATABASE_FILE):

            with open(DATABASE_FILE, "w") as f:
                json.dump({}, f)

    def save_student(self, student):

        data = self._load_data()

        data[student.student_id] = {
            "student_id": student.student_id,
            "nombre": student.nombre,
            "tipo": student.tipo,
            "correo": student.correo,
            "pagado": student.pagado
        }

        self._save_data(data)

        print("Guardado en JSON correctamente")

    def get_student(self, student_id):

        data = self._load_data()

        print("Datos cargados:", data)

        student_data = data.get(student_id)

        if not student_data:
            return None

        student = Student(
            student_id=student_data["student_id"],
            nombre=student_data["nombre"],
            tipo=student_data["tipo"],
            correo=student_data["correo"]
        )

        student.pagado = student_data["pagado"]

        return student

    def _load_data(self):

        with open(DATABASE_FILE, "r") as f:
            return json.load(f)

    def _save_data(self, data):

        with open(DATABASE_FILE, "w") as f:
            json.dump(data, f, indent=4)