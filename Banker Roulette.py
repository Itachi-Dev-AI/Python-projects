import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
#print(len(friends))

#1
random_friend = random.randint(0,4)

print(friends[random_friend])


#2

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

print(random.choice(friends))

#3
user_input = input("Please enter all names separated by a space\n")

names = user_input.split()

random_friend = random.randint(0,len(names)-1)

print(f"{names[random_friend]} will pay the bill!")