class NotificationService:

    def __init__(self, smtp):

        self.smtp = smtp

    def send_confirmation(self, email, order):

        self.smtp.sendmail(
            "shop@store.com",
            email,
            f"Order {order['id']} confirmed"
        )