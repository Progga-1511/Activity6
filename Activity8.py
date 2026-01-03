age= int(input("Enter your age: "))
if age>=18:
    print("You are eligible for driving license.")
else:
    print("You are not eligible for driving license.")
num=int(input("Enter a number: "))
if num>0:
    print("It is a positive number.")
else:
    print("It is a negative number.")
#odd or even
num1=int(input("Enter a number: "))
if num1%2==0:
    print("It is an even number.")
else:
    print("It is an odd number.")
#password checking
password=input("Enter password: ")
if password=="python123":
    print("Login is Successful")
actual_cost=int(input("Enter Actual Cost: "))
sale_cost=int(input("Enter Sales Cost: "))
if actual_cost<sale_cost:
    profit=sale_cost-actual_cost
    print("Profit: ",profit)
else:
    loss=actual_cost-sale_cost
    print("Loss: ",loss)

a=int(input("A= "))
b=int(input("B= "))
if a>b:
    print("A is larger than B")
else:
    print("B is larger than A")

