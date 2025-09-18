#USER PROFILE
user_name = "Grecee Mae Soriano"
user_age = 21
user_height = 1.61
user_city = "Pangasinan"
is_student = True

print("=== USER PROFILE ===")
print("Name:", user_name)
print("Age:", user_age)
print("Height:", user_height, "meters")
print("City:", user_city)
print("Student Status:", is_student)

#SIMPLE CALCULATOR
num1 = float(input("\nEnter first number: "))
num2 = float(input("Enter second number: "))

print(f"\nResults for {num1} and {num2}:")
print(f"Addition: {num1} + {num2} = {num1 + num2}")
print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
print(f"Multiplication: {num1} × {num2} = {num1 * num2}")
print(f"Division: {num1} ÷ {num2} = {num1 / num2}")
print(f"Modulus: {num1} % {num2} = {num1 % num2}")
print(f"Exponentiation: {num1} ^ {num2} = {num1 ** num2}")
print(f"Floor Division: {num1} // {num2} = {num1 // num2}")

#STRING OPERATIONS
print("\n=== STRING OPERATIONS ===")
greeting = f"Hello, {user_name} from {user_city}!"
print("Concatenated greeting:", greeting)
print("-" * 30)
print("Name in uppercase:", user_name.upper())
print("Name in lowercase:", user_name.lower())
print("Name length:", len(user_name), "characters")
print(f"Formatted user info: {user_name} is {user_age} years old, {user_height}m tall, and lives in {user_city}.")

#DATA TYPE INFORMATION
print("\n=== DATA TYPE INFORMATION ===")
print("Type of user_name:", type(user_name))
print("Type of user_age:", type(user_age))
print("Type of user_height:", type(user_height))
print("Type of is_student:", type(is_student))
print("Type of addition result:", type(num1 + num2))

#COMPARISON OPERATIONS
print("\n=== COMPARISON OPERATIONS ===")
print(f"Is {num1} equal to {num2}? {num1 == num2}")
print(f"Is {num1} greater than {num2}? {num1 > num2}")
print(f"Is {num1} less than or equal to {num2}? {num1 <= num2}")

print("\n=== ACTIVITY COMPLETE ===")
