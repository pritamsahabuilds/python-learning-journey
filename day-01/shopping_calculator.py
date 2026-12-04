name = input("What's your name:")
num1 = int(input("Enter first product price:"))
num2 = int(input("Enter second product price:"))
num3 = int(input("Enter third product price:"))
num4 = int(input("Enter forth product price:"))
num5 = int(input("Enter fifth product price:"))
num6 = int(input("Enter sixth product price:"))

prices = [num1, num2, num3, num4, num5, num6]

total = sum(prices)

print("Hello", name)
print("Your total bill amount is:", total)