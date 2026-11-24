class Customer():
    customer_ID_number = 0
    def __init__(self, lname, phonenumber):
        self.last_name = lname
        self.phone_number = phonenumber
        Customer.customer_ID_number += 1
        self.ID_number = Customer.customer_ID_number

    def display(self):
        print(f"Last name: {self.last_name}\nPhone number: {self.phone_number}")