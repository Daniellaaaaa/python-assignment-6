def start():
	while True:
		print('''

						TASKS TO PERFORM

1. Calculate Bmi		7. Parking Fee			13. Gas station bill		19. Calculate age	25. Weather advice 
2. Discounted price		8. Word Count			14. Leap Year			20. Salary after tax
3. Movie ticket price		9. Capitalize names		15. Password strength		21. Water bill
4. Shopping total		10. Student score(pass/fail)	16. Shirt order			22. Longest word
5. Convert time to seconds 	11. Calculate fine		17. To find mode		23. Banking withdraw
6. Find Median number 		12. Convert currency		18. Student average		24. Calculate grade point


''')

		user_choice=int(input("What task do you want to perform: "))
		call_function(user_choice)


def call_function(choice):
	if choice == 1:
		weight=float(input("Enter weight: "))
		height=float(input("Enter height: "))
		print(task26_calculate_bmi(weight, height))

	elif choice ==2:
		price=float(input("Enter price: "))
		discount_percent=float(input("Enter discount percent: "))
		print(task27_discounted_price(price, discount_percent))	

	elif choice ==3:
		age=int(input("Enter age: "))
		print(task28_movie_ticket_price(age))	

def task26_calculate_bmi(weight, height):		
	if weight > 0 and height > 0:
		BMI = weight / (height**2)
		return f"BMI:{BMI:.2f}"

	else:
		return "Values should be greater than zero"	


def task27_discounted_price(price, discount_percent):
	if price > 0 and discount_percent > 0:
		if discount_percent >= 0 and discount_percent <=100:
			new_price=price-((discount_percent/100)* price)

			return f"Final price: {new_price}"
		else:
			return "Invalid value for percentage"	

	else:
		return "Values should be greater than zero"		

def task28_movie_ticket_price(age):
	if age >= 60:
		return f"Ticket price: 600"

	elif age >= 18 and age < 60:
		return f"Ticket price: 1000"	

	elif age >= 12	and age < 18:
		return f"Ticket price: 700"

	elif age > 0 and age < 12:
		return f"Ticket price: 500"	

	else: 
		return f"Invalid age"	



start()	
