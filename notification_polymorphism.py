class Notification:
    def send(self):
        pass


class EmailNotification(Notification):
    def send(self):
        print("Sending Email Notification")


class SMSNotification(Notification):
    def send(self):
        print("Sending SMS Notification")


class WhatsAppNotification(Notification):
    def send(self):
        print("Sending WhatsApp Notification")


# Polymorphism
notifications = [
    EmailNotification(),
    SMSNotification(),
    WhatsAppNotification()
]

for n in notifications:
    n.send()
