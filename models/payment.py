from .payment_status import PaymentStatus

class Payment:

    def __init__(self, ticket, amount):
        self.ticket = ticket
        self.amount = amount
        self.status = None

    def pay(self):
        self.status = PaymentStatus.SUCCESS
        return True
