from customer import *

class Rental():
	rental_ID_number = 0
	def __init__(self, skies_rented, snowboards_rented, rental_length, customer_ID_number):
		self.skies_rented = skies_rented
		self.snowboards_rented = snowboards_rented
		self.rental_length = rental_length
		self.customer_ID_number = customer_ID_number
		Rental.rental_ID_number += 1
		self.ID_number = Rental.rental_ID_number
		self.IsClosed = False

	def display(self):
		print(f"Rental ID: {self.ID_number}\nskies rented: {self.skies_rented}\nSnowboards rented: {self.snowboards_rented}\nRental length: {self.rental_length}")
