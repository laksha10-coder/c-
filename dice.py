import random
count = 0

while True:
 choice = input("Roll the dice (y/n)").lower()
 if choice =="y":
    number = int(input("how many dice do you want to roll?"))

    for i in range(number):
       die=random.randint(1,6)
       print(die)
    count += 1
    print("You rolled the dice",count,"times")

 elif choice =="n":
    print("Thanks for playing!")
    print("total rolls:",count)
    break
 else:
    print("Invalid choice")    
