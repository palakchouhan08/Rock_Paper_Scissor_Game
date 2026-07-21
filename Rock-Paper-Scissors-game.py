# game rock paper scissor

import random as rd

choices=["paper","rock","scissor"]

computer=rd.choice(choices)
user=input("Choose Rock or paper Or Scissor: ")
print("Computer choice: ",computer)
if user not in choices:
    print("Invalid choice!!")
elif user==computer:
    print("Tie")
elif (user=="paper" and computer=="rock")or (user=="rock" and computer=="scissor")or(user=="scissor" and computer=="paper") :
    print("Congrats!!YOU WIN")
else:
    print("sorry!!Computer wins")    

