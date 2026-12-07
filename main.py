from customer import *
from rental import *
from shop import *

def tests(the_shop):
            the_shop.add_customer("smith", "111-111-1111")
            the_shop.add_customer("perry", "444-444-4444")
            the_shop.add_customer("kreek", "666-111-1111")
            the_shop.add_rental(2, 4, 5, 1)
            test_customer = the_shop.find_customer(1)
            test_customer.display()
            test_rental = the_shop.find_rental(1)
            test_rental.display()
            the_shop.complete_rental(1)
            the_shop.setup_inventory()


def new_customer(the_shop):
    last_name = input("Whats the last name? ")
    phone_number = input("Whats the phone number? ")
    the_shop.add_customer(last_name, phone_number)

def display_customer(the_shop):
    the_ID = int(input("Whats the ID number? "))
    the_customer = the_shop.find_customer(the_ID)
    the_customer.display()
    

def display_customer_rentals(the_shop):
    the_ID = int(input("Whats the ID number? "))
    the_customer = the_shop.find_customer(the_ID)
    the_customer.display()
    rentals = the_shop.find_rentals_for_customer(the_ID)
    for rental in rentals:
        rental.display()
   

def open_rentals(the_shop):
    for rental in the_shop.rentals_list:
        if rental.IsClosed == False:
            rental.display()

def new_rental(the_shop):
    does_customerID_exist = input("Does the customer ID already exist? (yes or no) ")
    if does_customerID_exist == "no":
        print("please add a customer")
    elif does_customerID_exist == "yes":
        skies_rented = int(input("How many skies rented? "))
        snowboards_rented = int(input("How many snowboards rented? "))
        rental_length = int(input("How long are you renting for? (in Hours) "))
        customer_ID_number = int(input("What is the ID of the customer whose renting? "))
        the_shop.add_rental(skies_rented, snowboards_rented, rental_length, customer_ID_number)

def return_rental(the_shop):
    rental_ID = int(input("What is the ID of the rental to return? "))
    the_shop.complete_rental(rental_ID)

def display_current_inventory(the_shop):
    print(f"There are {the_shop.number_of_skis_in_inventory} skies in inventory")
    print(f"There are {the_shop.number_of_snowboards_in_inventory} snowboards in inventory")

def display_statistics(the_shop):
    print(f"The shop has made {the_shop.total_income} dollars")
    print(f"There are {len(the_shop.customer_list)} customers in the shop")
    print(f"There are {len(the_shop.rentals_list)} rentals in the shop")




def main():
    the_shop = Shop(25, 40)
    menu_open = True
    while menu_open == True:

        choice = int(input("Welcome to the shop menu! please select and action\n1 for make a new customer"
                            "\n2 for customer information\n3 for customer rentals\n4 for all open rentals"
                            "\n5 to make a new rental\n6 to return a rental\n7 to display current inventory"
                            "\n8 to see aggregate statistics\n9 to close the menu "))
        if choice == 1:
            new_customer(the_shop)
        elif choice == 2:
            display_customer(the_shop)
        elif choice == 3:
            display_customer_rentals(the_shop)
        elif choice == 4:
            open_rentals(the_shop)
        elif choice == 5:
            new_rental(the_shop)
        elif choice == 6:
            return_rental(the_shop)
        elif choice == 7:
            display_current_inventory(the_shop)
        elif choice == 8:
            display_statistics(the_shop)
        elif choice == 9:
            menu_open = False


main()