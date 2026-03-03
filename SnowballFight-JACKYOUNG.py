import random

print("Welcome to the snowball fight! You will choose number 1, 2, or 3 to choose where to throw and the same for where you want to stand! Whoever hits each other 10 times first, WINS!")

comp_health = 100
my_health = 100

while comp_health > 0 or my_health > 0:
    comp_position = random.randint(1,3)
    comp_throw = random.randint(1,3)
    player_throw = int(input("Where do you want to throw the snowball? >>"))
    player_position = int(input("Where do you want to stand? >>"))
    if player_position > 3 or player_position < 0:
        print("You're out of bounds!")
        player_position = int(input('Choose another position!'))
    if player_throw == comp_position:
        comp_health -= 10
        print("Congratulations! You hit the other player! They lose 10 health!\n")
    if comp_throw == player_position:
        my_health -= 10
        print("Oh no! You were hit! You lose 10 health!\n")
        
        

if player_health == 0:
    print('You Win!')
elif my_health == 0:
    print('You Lost :(')