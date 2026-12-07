from customer import *
from rental import *

class Shop():
    def __init__(self, number_of_skis_in_inventory, number_of_snowboards_in_inventory):
        self.setup_inventory(number_of_skis_in_inventory, number_of_snowboards_in_inventory)
        self.customer_list = []
        self.rentals_list = []
        self.total_income = 0

    def find_customer(self, intCustomerIDtoFind):
        for customer in self.customer_list:
            print(customer.ID_number)
            if customer.ID_number == intCustomerIDtoFind:
                return customer

    def find_rental(self, RentalIDtoFind):
        for rental in self.rentals_list:
            if rental.ID_number == RentalIDtoFind:
                return rental
        return None

    def find_rentals_for_customer(self, customer_ID_number):
        customers_rentals = []
        for rental in self.rentals_list:
            if rental.customer_ID_number == customer_ID_number:
                customers_rentals.append(rental)
        return customers_rentals

    def add_customer(self, lname, phonenumber):
        new_customer = Customer(lname, phonenumber)
        self.customer_list.append(new_customer)
        print(self.customer_list)
       
        print(f"Customer ID number is {new_customer.ID_number}")

    def add_rental(self, skies_rented, snowboards_rented, rental_length, customer_ID_number):
        new_rental = Rental(skies_rented, snowboards_rented, rental_length, customer_ID_number)
        self.number_of_skis_in_inventory -= skies_rented
        self.number_of_snowboards_in_inventory -= snowboards_rented
        self.rentals_list.append(new_rental)
        print(f"Rental ID number is {new_rental.rental_ID_number}")

    def complete_rental(self, intRentalID):
        rental = self.find_rental(intRentalID)
        if rental is None:
            print("Rental not found")
            return
        else:
            rental.IsClosed = True
            self.number_of_skis_in_inventory += rental.skies_rented
            self.number_of_snowboards_in_inventory += rental.snowboards_rented
            charge = (rental.skies_rented * 15) + (rental.snowboards_rented * 10)
            self.total_income += charge
            print(f"total charge is {charge}")
            print("Rental retuned!")
            self.rentals_list.remove(rental)

    def setup_inventory(self, intNumberOfSkis, intNumberOfSnowboards):
        self.number_of_skis_in_inventory = intNumberOfSkis
        self.number_of_snowboards_in_inventory = intNumberOfSnowboards

    





