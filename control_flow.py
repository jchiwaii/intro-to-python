# Checking a condition and executing code based on the result

number = 10
if number > 5:
    print("The number is greater than 5.")
elif number == 5:
    print("The number is equal to 5.")
else:
    print("The number is less than 5.")

# Nested conditions

age = 7
if age >= 18:
    if age < 30:
        print("You are a young adult.")
    else:
        print("You are an adult.")
else:
    print("You are a minor.")   
    
# For loops

# for item in sequence:
#     # Code to execute for each item in the sequence
#     print(item) 

fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print("I like", fruit)
    
# Loop through a range of numbers

for i in range(5):
    print("Number:", i) # [ 0, 1, 2, 3, 4 ]
    
# While loops

count = 0
while count < 5:
    print("Count:", count)
    count += 1
    
# Break and continue statements

for i in range(10):
    if i == 5:
        print("Breaking the loop at i =", i)
        break
    if i % 2 == 0:
        print("Skipping even number:", i)
        continue
    print("Current number:", i)
    
# Check if a number is prime

num = 29
is_prime = True
if num <= 1:
    is_prime = False
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

print(f"{num} is {'a prime number' if is_prime else 'not a prime number'}.")

# Menu driven program

while True:
    print("\nMenu:")
    print("1. Say Hello")
    print("2. Add two numbers")
    print("3. Subtract two numbers")
    print("4. Divide two numbers")
    print("5. Multiply two numbers")
    print("6. Exit")
    
    choice = input("Enter your choice (1-6): ")
    
    if choice == '1':
        print("Hello!")
    elif choice == '2':
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 + num2
        print("The sum is:", result)
    elif choice == '3':
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 - num2
        print("The difference is:", result)
    elif choice == '4':
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if num2 == 0:
            print("Error: Cannot divide by zero.")
            continue
        result = num1 / num2
        print("The quotient is:", result)
    elif choice == '5':
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        result = num1 * num2
        print("The product is:", result)
    elif choice == '6':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")