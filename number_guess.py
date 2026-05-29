import random
number_to_guess = random.randint(1,100)
while True:
 try:
  guess = int(input("enter the number between 1 to 100 "))
  if guess<number_to_guess:
   print("too low!")
  elif guess>number_to_guess:
   print("too high!")
  else:
   print("You guessed corret number") 
   break
 except ValueError:
  print("Please enter the valid number") 
