# # Question 1: Write a Python program that works as a basic calculator with continuous use

# # Define each calculator operation

# # For Addition
# def add(a, b):
#     return a + b

# # For Subtraction
# def subtract(a, b):
#     if b > a:
#         raise ValueError("Result will be negative")
#     else:
#         return a - b

# # For Multiplication
# def multiply(a, b):
#     return a * b

# # For Division
# def divide(a, b):
#     if b!= 0:
#         raise ZeroDivisionError("Cannot Divide by Zero")
#     else:
#         return a / b

# # Display operations of the calculator
# print("\n----Basic Calculator")
# print("1. Add")
# print("2. Subtract")
# print("3. Multiply")
# print("4. Divide")
# print("5. Exit program")


# # Take input from the user for operation choice

# def main():
#     while True:
#         try:
#             choice = input("please enter a choice (1/2/3/4): ")
#             if choice in ('1','2','3','4'):
#                 num1 = float(input("Enter first number: "))
#                 num2 = float(input("Enter second number: "))
#                 if choice == '1':
#                     print(f"The sum of {num1} and {num2}:", add(num1, num2))
#                 elif choice == '2':
#                     print(f"Answer (Subtraction):", subtract(num1, num2))
#                 elif choice == '3':
#                     print(f"Answer (Multiplication):", multiply(num1, num2))
#                 elif choice == '4':
#                     print(f"Answer (Division):", divide(num1, num2))
#             elif choice == '5':
#                 break
#             else:
#                 raise ValueError ("Invalid input")
#             user = input("Do you want to perform another operation? Yes or No: ").lower().strip()
#             if user == 'yes':
#                 continue
#             else:
#                 print("You have exited the program") #To exit the program
#                 break
#         except ValueError as e:
#             print(e)

# if __name__ == "__main__":
#      main()





# Question 2: Complete the missing parts of the program below so that
# it keeps asking the user for a number and tells whether it is even or odd.


# Answer
# while True:
#     user_input = input("Enter a number (or type 'exit' to quit): ")
#     if user_input == "exit":
#         print("Goodbye!")
#         break        # break out of loop
    
#     num = int(user_input)   # convert to integer
#     if num % 2 == 0:
#         print("The number is even")
#     else:
#         print("The number is odd")




## Question 3:

## Answer

while True:

            age = input("Enter your age (or type exit to quit): ")
            if age.lower() == "exit":
                print("Goodbye!")
                break
            try:
                age_input = int(age)
                if age_input >= 18:
                    print("You can vote")
                elif age_input == "" :
                    print("Please enter a valid input")
                else:
                    print("You cannot vote")
            except ValueError:
                print("Invalid input, input a number")
            except Exception as e:
                print("Unexpected error:", e)



            
                
            
