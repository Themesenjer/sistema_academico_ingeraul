from abc import ABC, abstractmethod

class StudentRepository(ABC):

    @abstractmethod
    def save_student(self, student):
        pass

    @abstractmethod
    def get_student(self, student_id):
        pass


class NotificationService(ABC):

    @abstractmethod
    def send(self, email, message):
        pass