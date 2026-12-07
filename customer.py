class Customer():
    next_customer_ID_number = 0
    def __init__(self, lname, phonenumber):
        self.last_name = lname
        self.phone_number = phonenumber
        Customer.next_customer_ID_number += 1
        self.ID_number = Customer.next_customer_ID_number

    def display(self):
        print(f"Customer ID: {self.ID_number}\nLast name: {self.last_name}\nPhone number: {self.phone_number}")