print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? Small, Medium or Large: ").lower()
Bill = 0
if size == "small":
    Bill = 15
    print("That's 15$")
elif size == "medium":
    Bill = 20
    print("That's 20$")
elif size == "large":
    Bill = 25
    print("That's 25$")
else:
    print("Invalid input. Please enter either 'Small' , 'Medium' or 'Large'.")
    
pepperoni = input("Do you want pepperoni on your pizza? Yes or No: ").lower()
if pepperoni == "yes" and size == "small":
    Bill += 2
    print("That's 2$")
if pepperoni == "yes" and size == "medium":
    Bill += 3
    print("That's 3$")
if pepperoni == "yes" and size == "large":
    Bill += 3
    print("That's 3$")
    
extra_cheese = input("Do you want extra cheese? Yes or No: ").lower()

if extra_cheese == "yes":
    Bill += 1
    print("That's 1$")
    

print(f"Your final bill is: ${Bill}.")
print("Thank you for choosing Python Pizza Deliveries!")
