count=0

def start():
	while True:
		print('''

					TASKS TO PERFORM-(press '0' to exit)

1. Sum two numbers		7. Find maximum number		13. Scope of Variable		19. Minimum Number	25. Scope Counter
2. Square a number		8. Even or Odd number		14. Sum a list			20. Simple Interest
3. Greet a user			9. Number of vowels		15. Average in list		21. Calculator
4. Area of rectangle		10. Multiply a list		16. Factorial			22. String Length
5. Perimeter of a square	11. Reverse a string		17. Palindrome			23. Grading system
6. Celcius to fahrenheit 	12. Prime Number		18. Minutes to hours		24. Swap Values


''')

		user_choice=int(input("What task do you want to perform: "))
		call_function(user_choice)


def call_function(choice):
	if choice == 1:
		first_num=float(input("First Number: "))
		second_num=float(input("Second Number: "))
		print(task1_sum_of_two_numbers(first_num, second_num))

	elif choice == 2:
		num=float(input("Enter number you want to square: "))	
		print(task2_square_number(num))
		
	elif choice == 3:
		name=input("Enter name: ")
		print(task3_greet_user(name))

	elif choice == 4:
		length=float(input("Enter length: "))
		width=float(input("Enter width: "))
		print(task4_area_of_rectangle(length, width))		

	elif choice == 5:
		side=float(input("Enter length: "))	
		print(task5_perimeter_of_square(side))

	elif choice == 6:
		celsius=float(input("Enter celsius value: "))
		print(task6_celsius_to_fahrenheit(celsius))	

	elif choice == 7:
		a=float(input("Enter first value: "))
		b=float(input("Enter second value: "))
		c=float(input("Enter third value: "))
		print(task7_find_max(a, b, c))

	elif choice == 8:
		n=int(input("Enter Number: "))	
		print(task8_even_or_odd(n))
		
	elif choice == 9:
		word=input("Enter word: ")
		print(task9_count_vowels(word))	

	elif choice == 10:
		numbers=[1, 2, 3, 4]
		print(f"The list is {numbers}")
		print(task10_multiply_list(numbers))	

	elif choice == 11:
		text=input("Enter word to reverse: ")
		print(task11_reverse_string(text))

	elif choice == 12:
		n=int(input("Enter number: "))
		print(task12_is_prime(n))

	elif choice == 13:
		var1="Global variable"
		print(var1)
		print(task13_scope_demo())

	elif choice == 14:
		numbers=[1, 2, 3, 4]
		print(f"The list is {numbers}")
		print(task14_sum_list(numbers))

	elif choice == 15:
		numbers=[1, 2, 3, 4]
		print(f"The list is {numbers}")
		print(task15_average_of_list(numbers))	

	elif choice == 16:
		n=int(input("Enter Number: "))
		print(task16_factorial(n))

	elif choice == 17:
		word=input("Enter word: ")
		print(task17_palindrome_check(word))	
	
	elif choice == 18:
		minutes=int(input("Enter minutes: "))
		print(task18_convert_minutes_to_hours(minutes))

	elif choice == 19:
		numbers=[4, 3, 1, 2]
		print(f"The list is {numbers}")
		print(task19_find_min(numbers))

	elif choice == 20:
		principal=float(input("Enter principal value: "))
		rate=float(input("Enter rate: "))
		time=float(input("Enter time: "))
		print(task20_simple_interest(principal, rate, time))	

	elif choice == 21:
		a=float(input("Enter first number: "))
		b=float(input("Enter second number: "))
		operation=input("Enter operation(+, -, *, /): ")
		print(task21_calculator(a, b, operation))

	elif choice == 22:
		text=input("Enter word: ")
		print(task22_string_length(text))	

	elif choice == 23:
		score=float(input("Enter student score: "))
		print(task23_grade_student(score))	

	elif choice == 24:
		a=float(input("Enter first number: "))
		b=float(input("Enter second number: "))
		print("Values: ", (a, b))
		print(task24_swap_values(a, b))

	elif choice == 25:
		print(f"Value of global variable (before calling function): {count} ")
		print(task25_scope_counter())		
		print(f"Value of global variable (after calling function): {count} ")

	elif choice == 0:
		print("Exiting...")
		exit()
	else:
		print("Invalid input")


def task1_sum_of_two_numbers(a, b):
	addition=a + b
	return f"Sum: {addition}"
			

def task2_square_number(n):
	square=n**2
	return f"Square of {n} is {square}"			

def task3_greet_user(name):
	if len(name)>0:
		return f"Hello, {name}!"
	else:
		return f"Name can't be empty"	

def task4_area_of_rectangle(length, width):
	if length>0 and width >0:
		area=length*width
		return f"Area is {area}cm"
	else:
		return "Values should be greater than zero "	

def task5_perimeter_of_square(side):
	if side > 0:
		perimeter=4*side
		return f"Perimeter is {perimeter}"

	else:
		return "Values should be greater than zero"

def task6_celsius_to_fahrenheit(celsius):
	if celsius > 0:
		formula=(celsius * 9/5) + 32
		return f"Equivalent fahrenheit value: {formula}F"

	else:
		return "Values should be greater than zero"	

def task7_find_max(a, b, c):
	list_max=[a, b, c]
	max_value=a
	for i in list_max:
		if i > max_value:
			max_value=i
	return f"Maximum value is {max_value}"		
				
def task8_even_or_odd(n):
	if n % 2 == 0:
		return f"{n} is an Even number."
	else:
		return f"{n} is an Odd number"				

def task9_count_vowels(word):

	vowels="aeiou"
	dict_1={}
	if len(word) > 0:
		for text in word:
			if text in vowels:
				if text in dict_1:
					dict_1[text]+=1

				else:
					dict_1[text]=1

		dict_2=list(dict_1.keys())
		dict_3=len(dict_2)
		return f"Number of vowels: {dict_3}"

	else:
		return f"Word shouldn't be empty"	

def task10_multiply_list(numbers):
	
	prod=1
	for num in range(len(numbers)):
		
		prod*=numbers[num]
	return f"The product of the numbers: {prod}"		

def task11_reverse_string(text):
	if len(text) > 0:
		return f"Reversed word: {text[::-1]}"
	else:
		return f"Word cannot be empty"	
		
		
def task12_is_prime(n):
	if n > 1 :
		
		for i in range(2, n):
			if n%i==0:
				return False			
		return True
	else:
		return f"Prime number should be greater than 1"				

def task13_scope_demo():
	var1="Local Variable"	
	return var1


def task14_sum_list(numbers):	
	add=0
	for num in range(len(numbers)):
		
		add+=numbers[num]
	return f"The sum of the numbers: {add}"		

def task15_average_of_list(numbers):
	length=len(numbers)
	add=0
	for num in range(length):
		add+=numbers[num]
	average=add/length
	return f"The average is {average}"	

def task16_factorial(n):
	factorial=1
	if n > 0:
		for i in range(1, n+1):
			factorial*=i
		return f"The factorial of {n} is {factorial}"

	else:
		return f"Number should be greater than zero"		

def task17_palindrome_check(word):
	if len(word)> 0:
		if word[::-1]==word[::]:
			return True
		return False
	else:
		return "Word should not be empty"		

def task18_convert_minutes_to_hours(minutes):
	conv_1=minutes//60
	conv_2=conv_1*60
	conv_3=minutes-conv_2

	return f"{conv_1} hours, {conv_3} minutes "

def task19_find_min(numbers):
	min_value=numbers[0]
	for i in numbers:
		if i < min_value:
			min_value=i
	return f"Maximum value is {min_value}"		

def task20_simple_interest(principal, rate, time):
	if principal > 0 and rate > 0 and time > 0:
		interest=(principal * rate * time) / 100
		return f"The interest is {interest}"	
	else:
		return f"Values should be greater than zero"	

def task21_calculator(a, b, operation):	
	if operation == "+":
		add=a+b
		return f"The sum is {add}"
	elif operation == "-":
		sub=a-b
		return f"The value is {sub}"
	elif operation == "*":
		mul=a*b
		return f"The value is {mul}"
	elif operation == "/":
		if b == 0:
			return f"Divisor cannot be zero"
		else:
			div=a/b
			return f"The value is {div}"	
	else:
		return f"Invalid operator"			

def task22_string_length(text):
	count=0
	for i in text:
		count+=1
	return f"Length is {count}"			

def task23_grade_student(score):
	if score >= 70 and score <= 100:
		return "A"

	elif score >= 60 and score < 70:
		return "B"
	
	elif score >= 50 and score < 60:
		return "C"

	elif score >= 40 and score < 50:
		return "D"

	elif score >= 30 and score < 40:
		return "E"

	elif score >= 0 and score < 30:
		return "F"

	else:
		return f"Invalid range of score"	


def task24_swap_values(a, b):
	swap=(b, a)
	return f"Swap: {swap}"

def task25_scope_counter():
	global count
	count+=1

	return f"Value inside the function: {count}"

start()   
