def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    return x / y

print("Enter your choice: ")
print("1. Add")
print("2. Subtract")    
print("3. Multiply")
print("4. Divide")

choice = input("Enter Your choice (1-4): ")

x = int(input("Enter your first number: "))
y = int(input("Enter your second number: "))


if choice == "1":
    print("Result: ", add(x, y))

elif choice == "2":
    print("Result: ", sub(x, y))

elif choice == "3":
    print("Result: ", multiply(x, y))

elif choice == "4":
    print("Result: ", divide(x, y))
