# try:
#     number = int(input("Enter any number of your liking: "))
#     print(number)
# except ValueError:
#     number = input("Invalid input! Enter a number: ")
#     print(number)








# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number

#     print(result)

# except ValueError:
#     print("Invalid input! Please enter a valid number.")

# except ZeroDivisionError:
#     print("Division by zero is not allowed.")








# try:
#     number = int(input("Enter a number: "))
#     print(number)

# except ValueError:
#     print("Invalid number! Enter a number.")

# else:
#     print("Valid number!")








try:
    number = int(input("Enter a number: "))
    print(number)

except ValueError:
    print("Invalid number! Enter a number.")

finally:
    print("program finished")
