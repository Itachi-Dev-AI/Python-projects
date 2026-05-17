print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ").upper()
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ").upper()
extra_cheese = input("Do you want extra cheese? Y or N: ").upper()

Bill = 0
if size == "S":
    Bill = 15
elif size == "M":
    Bill = 20
elif size == "L":
    Bill = 25
else:
    print("Invalid input. Please enter either 'S' , 'M' or 'L'.")

if pepperoni == "Y" and size == "S":
    Bill += 2
if pepperoni == "Y" and size == "M":
    Bill += 3
if pepperoni == "Y" and size == "L":
    Bill += 3

if extra_cheese == "Y":
    Bill += 1

print(f"Your final bill is: ${Bill}.")