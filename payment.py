class Payment:
    """Represent a payment made for a gym membership"""
    def __init__(self, payment_id, membership_id, amount, payment_date, payment_method):
        self.payment_id = payment_id
        self.membership_id = membership_id
        self.amount = amount
        self.payment_date = payment_date
        self.payment_method = payment_method

    def display_payment(self):
        print("Payment ID:", self.payment_id)
        print("Membership ID:", self.membership_id)
        print("Amount:", self.amount)
        print("Payment Date:", self.payment_date)
        print("Payment Method:", self.payment_method)

    def update_payment_method(self, new_payment_method):
        if new_payment_method:
            self.payment_method = new_payment_method
            return True
        return False    

    def update_amount(self, new_amount):
        if new_amount >= 0:
            self.amount = new_amount
            return True
        return False  
