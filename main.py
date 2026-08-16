import random
print("=====Rock Paper Scissors=====")
print("Choose Game Mode: ")
print("1. Single Round")
print("2. Best of 3")
# game_mode = input("Enter your choice (1 or 2): ")
choices = ["Rock", "Paper", "Scissors"]
play_again = "Y"
# your_score = 0
# computer_score = 0
# draw_count = 0 
def play_one_round():
    while True:
        User_choice = input("Enter your choice, Rock/Paper/Scissors: ")
        User_choice = User_choice.strip().title()
        if User_choice in choices:
            break
        print("Invalid choice!")
    computer_choice = random.choice(choices)
    print(computer_choice)   
    if(computer_choice==User_choice):
            print("It's a draw!")
            return "Draw"
    elif(User_choice == "Rock" and computer_choice == "Scissors"):
        print("You Win!")
        return "User"
    elif(User_choice == "Paper" and computer_choice == "Rock"):
            print("You win!") 
            return "User"
    elif(User_choice == "Scissors" and computer_choice == "Paper"):
            print("You win!")
            return "User"
    else:
         print("Computer Wins!")
         return "Computer"
#result = play_one_round()   
#print("Function returned: ", result)     
while play_again == "Y":
    game_mode = input("Enter your choice (1 or 2): ")
    your_score = 0
    computer_score = 0
    draw_count = 0 
    if game_mode == "1":
         result = play_one_round()
         if result == "User":  
                  your_score = your_score + 1
         elif result == "Computer":
                  computer_score = computer_score + 1
         else:
                  draw_count = draw_count + 1  
    elif game_mode == "2":
          while your_score < 2 and computer_score < 2:
                result = play_one_round()
                if result == "User":  
                        your_score = your_score + 1
                elif result == "Computer":
                         computer_score = computer_score + 1
                else:
                      draw_count = draw_count + 1 
                           


    # if result == "User":   # from here 
    #      your_score = your_score + 1
    # elif result == "Computer":
    #      computer_score = computer_score + 1
    # else:
    #      draw_count = draw_count + 1          
         
    # User_choice = input("Enter your choice, Rock/Paper/Scissors: ")
    # User_choice = User_choice.strip().title()
    # if User_choice not in choices:
    #     print("Invalid choice!")
    #     continue
    # print(User_choice)
    # computer_choice = random.choice(choices)
    # print(computer_choice)
    # if(computer_choice==User_choice):
    #     print("It's a draw!")
    #     draw_count = draw_count + 1
    # elif(User_choice == "Rock" and computer_choice == "Scissors"):
    #     print("You win!") 
    #     your_score = your_score + 1
    # elif(User_choice == "Paper" and computer_choice == "Rock"):
    #     print("You win!") 
    #     your_score = your_score + 1
    # elif(User_choice == "Scissors" and computer_choice == "Paper"):
    #     print("You win!")
    #     your_score = your_score + 1
    # else:
    #     print("Computer Wins!") 
    #     computer_score = computer_score + 1

    print("\n-----Scoreboard-----")
    print("Your Score: ", your_score)
    print("Computer's Score: ", computer_score)
    print("Draw Count: ", draw_count)
    print("---------------------")
    
    play_again = input("play_again? (y/N):").strip().upper() 