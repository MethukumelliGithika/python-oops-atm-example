class Payment:
    def pay(self, amount):
        print("Paying amount:", amount)


class CardPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using Credit/Debit Card")


class UpiPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "using UPI")


# Polymorphism in action
payments = [
    CardPayment(),
    UpiPayment()
]

for p in payments:
    p.pay(1000)
