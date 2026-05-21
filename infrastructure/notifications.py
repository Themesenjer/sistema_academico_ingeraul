from domain.interfaces import NotificationService

class EmailNotificationService(NotificationService):

    def send(self, email, message):
        print(f"Enviando correo a {email}")
        print(message)