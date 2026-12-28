class CreditCardPayment:
    def process_payment(self, amount):
        print(f"Processing ₹{amount} via Credit Card. Applying 2% reward points.")

class UPIPayment:
    def process_payment(self, amount):
        print(f"Processing ₹{amount} via UPI. Instant bank transfer completed with zero fees.")

def checkout(payment_method, amount):
    payment_method.process_payment(amount)

card = CreditCardPayment()
upi = UPIPayment()
print("--- Checkout Payments ---")
checkout(card, 2500)
checkout(upi, 2500)
