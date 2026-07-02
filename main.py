choices = ["Rock", "Paper", "Scissors"]
User_choice = input("Enter your choice, Rock/Paper/Scissors: ")
User_choice = User_choice.strip().title()
print(User_choice)
import random
computer_choice = random.choice(choices)
print(computer_choice)
if(computer_choice==User_choice):
    print("It's a draw!")
elif(User_choice == "Rock" and computer_choice == "Scissors"):
    print("You win!") 
elif(User_choice == "Paper" and computer_choice == "Rock"):
    print("You win!") 
elif(User_choice == "Scissors" and computer_choice == "Paper"):
    print("You win!")
else:
    print("Computer Wins!")    