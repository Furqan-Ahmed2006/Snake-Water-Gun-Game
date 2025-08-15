import random
user_score=0
computer_score=0
def display_choice(choice):
    if choice == "snake": 
       return "🐍"
    elif choice == "water": 
       return "💧"
    else: 
       return "🔫"
def play_game():
   global user_score,computer_score
   print("-----Welcome To Snake,Water and GUN Game-----")
   print("Rules: Snake 🐍 > Water 💧 | Water 💧 > Gun 🔫 | Gun 🔫 > Snake 🐍\n Good Luck!")
   choices=["snake","water","gun"]
   computer=random.choice(choices)
   while True:
      user=input("Select your Choice:(Snake,Water,GUN)=").lower()
      if user in choices:
         break
      else:
         print("Invalid! Choice Please Enter a valid choice:")
   if user==computer:
      print("Game Tied! 😊")
   elif (user=="snake" and computer=="water") or (user=="gun" and computer=="snake") or (user=="water" and computer=="gun"):
      print("🎉Congratulations! You win")
      user_score+=1
   else:
      print("Oh No! Computer Wins! 😅")
      computer_score+=1
   print(f" Your Choice:{display_choice(user)}|| Computer Choice:{display_choice(computer)}")
   print("----Scoreboard----\n")
   print(f"Your Score:{user_score} | Computer score:{computer_score}")
play_game()
while True:
   confirmation=input("Do You want To play Again!(Yes/No)=").lower()
   if confirmation not in ["yes","no"]:
      print("Please Enter a valid confirmation(yes/no):")
      continue
   elif confirmation=="yes":
      play_game()
   else:
      print("------Game Over: FInal Scoreboard 🏆-----\n")
      print(f"Your Score: {user_score} | Computer Score: {computer_score}")
      print("---Exit you from the Game---👋")
      break