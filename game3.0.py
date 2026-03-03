#Jack Young, Homework 4, 3/17/2025



#Start game in Room 1
def start_game():
    print('You mysteriously wake up in a cave. It\'s dark but it\'s familiar...')
    print('There\'s a compass sitting next to you. A familiar compass...')
    inventory.append('Compass')
    print(f'Inventory: {inventory}')
    room1()

def exit_game():
    print('---------------------------------------------------------------------')
    print('You see a light... It\'s getting bigger!')
    print('Did you make it out?')
    print('You step outside into the light...')
    print('---------------------------------------------------------------------')
    print('Mom: Are you Okay? You looked like you were having a bad dream...')
    print('Let me make you some breakfast...')
    

#Death function
def death():
    print('You have died...')
    print('GAME OVER')

def display_map():
    look_map = input('Would you like to look at the map? (Y/N) >>>>').upper()
    if look_map == 'Y':
        print('1-----        3 -------      ')
        print('|     |       |       |      ')
        print('|     |       |       |      ')
        print('|     |       |       |      ')
        print('|     ------- 2 ----- 5 ---- ')
        print('|             |       |    | ')
        print('|             |       |    | ')
        print('4 ----------- 6 ------     | ')
        print('  \\         /   \\        | ')
        print('   \\      /      \\       | ')
        print('    \\----8       7--------| ')
        print('         |                   ')
        print('         |                   ')
        print('         |                   ')
        print('         |                   ')
        print('        exit                 ')


#Initalize values: Gold, Health, Inventory, and Room Count
inventory = []
gold_count = 0
room1_count = 0
room2_count = 0 
room3_count = 0 
room4_count = 0 
room5_count = 0 
room6_count = 0 
room7_count = 0
room8_count = 0 
player_health = 100
tries = 0
beast_killed = 0

def fight_beast():
    global player_health
    global tries
    global beast_killed
    print('---------------------------------------------------------------------')
    beast_health = 100
    while beast_health > 0 and player_health > 0:
        hit = int(input('Where would you like to hit the beast? (1/2/3) >>>> '))
        tries += 1 
        if hit == 1:
            beast_health -= 25 
        elif hit == 2:
            beast_health -= 75
        elif hit == 3:
            beast_health -= 50
        else:
            print('You did not hit the beast')
    if tries == 2:
        print('You killed the beast! But you took 25 damage')
        player_health -= 25
        beast_killed += 1
    elif tries == 3:
        print('You killed the beast! But you took 50 damage')
        player_health -= 50
        beast_killed += 1
    elif tries == 4:
        print('You killed the beast! But you took 75 damage')
        player_health -= 75
        beast_killed += 1
    elif tries >= 5:
        death()
    print(f'You have {player_health} health')
    
    


#Room 1
def room1():
    global room1_count
    print('---------------------------------------------------------------------')
    print('You are in room 1')
    room1_count += 1
    if room1_count > 1:
        print(f'You have been to this room {room1_count} times')
    print('You feel unsafe. Mysterious noises are coming from the other rooms.')
    print('You must get out')
    print('---------------------------------------------------------------------')
    direction = input('Which direction would you like to go? (E/S) >>>>').upper()
    if direction == 'E':
        room2()
    elif direction == 'S':
        room4()
    else:
        print('You can\'t go that way!')
        direction = input('Which direction would you like to go? (E/S) >>>>> ').upper()
        if direction == 'E':
            room2()
        elif direction == 'S':
            room4()
#Room 2
def room2():
    global room2_count
    global room3_count
    global room5_count
    global gold_count
    print('---------------------------------------------------------------------')
    print('You are in room 2')
    room2_count += 1
    if room3_count == 1 and room2_count == 2 and beast_killed == 0:
        print('You escape the beast! But he is still lurking out there...')
    if room2_count > 1:
        print(f'You have been to room 2 {room2_count} times')
    print('You arrive in a room. A large room.')
    if room2_count == 1:
        print(f'You find some gold on the ground')
        gold_count += 10
        inventory.append(f'{gold_count} gold')
        print(f'Inventory: {inventory}')
    print(f'Looks like there isn\'t much left in this room')
    print('---------------------------------------------------------------------')
    print(f'You see 4 doors going 4 different directions')
    direction = input('Which direction would you like to go? (N/E/S/W) >>>>> ').upper()
    if direction == 'N':
        print(f'You walk down a dark hallway...')
        room3()
    elif direction == 'E':
        room5()
    elif direction == 'S':
        room6()
    elif direction == 'W':
        room1()
    else:
        print('You can\'t go that way!')
        direction = input('Which direction would you like to go? (N/E/S/W) >>>>> ').upper()
        if direction == 'N':
            print(f'You walk down a dark hallway...')
            room3()
        elif direction == 'E':
            room5()
        elif direction == 'S':
            room6()
        elif direction == 'W':
            room1()

#Room 3
def room3():
    global room3_count
    room3_count += 1
    print('---------------------------------------------------------------------')
    print('You have entered Room 3')
    if room3_count == 1 and 'Sword of the Cave' not in inventory:
        print('There\'s a large beast sleeping on the floor and 2 doors going East and South')
        print('It is asleep... but you realize that won\'t last long')
        print('THE BEAST HAS AWOKEN! RUN!')
        direction = input(f'Which direction do you want to run? (E/S) >>>>> ').upper()
        if direction == 'E':
            room5()
        elif direction == 'S':
            room2()
        else:
            print('---------------------------------------------------------------------')
            print('You can\'t run that way! The beast caught you!')
            death()
    elif room3_count == 1 and 'Sword of the Cave' in inventory:
        print('There\'s a large beast sleeping on the floor and 2 doors going East and South')
        print('It is asleep... but you realize that won\'t last long')
        print('THE BEAST HAS AWOKEN! Luckily you have a weapon to fight it')
        fight_beast()
        print('You defeated the beast! Now you can escape the cave without worrying...')
        direction = input(f'Which direction do you want to go? (E/S) >>>>> ').upper()
        if direction == 'E':
            room5()
        elif direction == 'S':
            room2()
    elif room3_count > 1 and room7_count == 0:
        print('The beast is no longer here')
        print(f'You have been here {room3_count} times')
        direction = input(f'Which direction do you want to go? (E/S) >>>>> ').upper()
        if direction == 'E':
            room5()
        elif direction == 'S':
            room2()
            
    elif room3_count >= 1 and room7_count >= 1 and beast_killed == 0:
        print('The beast is back in room 3!!!')
        if 'Sword of the Cave' not in inventory:
            print('You dont have a weapon to fight him! You have to run!')
            player_health -= 25
            print('You take 25 damage trying to escape!')
            direction = input(f'Which direction do you want to run? (E/S) >>>>> ').upper()
            if direction == 'E':
                room5()
            elif direction == 'S':
                room2()
        elif 'Sword of the Cave' in inventory:
            print('---------------------------------------------------------------------')
            'The beast is here! Luckily you have a weapon to fight him off!'
            fight_beast()
            'Finally! You can get out of this cave without having to worry...'
            direction = input(f'Which direction do you want to go? (E/S) >>>>> ').upper()
            if direction == 'E':
                room5()
            elif direction == 'S':
                room2()
#Room 4
def room4():
    global room4_count
    print('---------------------------------------------------------------------')
    print('You have entered Room 4')
    room4_count += 1
    if room4_count == 1:
        print('There is a chest in the middle of the room... It is a beautiful chest')
        open_chest = input('Would you like to open the chest? (Y/N) >>>>').upper()
        if open_chest == 'Y':
            print('There is a beautiful sword sitting in the chest...')
            print('---------------------------------------------------------------------')
            print('You have added the Sword of the Cave to your inventory')
            inventory.append('Sword of the Cave')
            print(inventory)
        elif open_chest == 'N':
            print('---------------------------------------------------------------------')
            print('There may be something useful in there... You must be very confident')
    elif room4_count > 1 and 'Sword of the Cave' in inventory:
        print('---------------------------------------------------------------------')
        print('You have been here before... This is where you got your sword')
        print('Looks like there isn\'t much left in this room')
    
    elif room4_count > 1 and 'Sword of the Cave' not in inventory:
        print('You have been here before... but you did not open the chest')
        open_chest = input('Would you like to open the chest? (Y/N) >>>')
        if open_chest == 'Y':
            print('There is a beautiful sword sitting in the chest...')
            print('---------------------------------------------------------------------')
            print('You have added the Sword of the Cave to your inventory')
            inventory.append('Sword of the Cave')
            print(inventory)
        elif open_chest == 'N':
            print('---------------------------------------------------------------------')
            print('There may be something useful in there... You must be very confident')
    print('---------------------------------------------------------------------')
    print('There are doors going in 3 different directions')
    direction = input('Which way would you like to go? (N/E/S) >>>>').upper()
    if direction == 'N':
        room1()
    elif direction == 'E':
        room6()
    elif direction == 'S':
        room8()
    else:
        print('You can\'t go that way')
        direction = input('Which way would you like to go? (N/E/S) >>>>').upper()
        if direction == 'N':
            room1()
        elif direction == 'E':
            room6()
        elif direction == 'S':
            room8()
    
#Room 5
def room5():
    global room5_count
    global room3_count
    global room7_count
    global beast_killed
    room5_count += 1
    print('You have entered room 5')
    if room3_count >= 1 and room7_count == 1 and beast_killed == 0:
        print('---------------------------------------------------------------------')
        print('You escaped the beast... but he is still lurking...')
        print(f'You have {player_health} health')
    
    
    
#Room 6
def room6():
    global room6_count
    global room7_count
    global room3_count
    room6_count += 1
    if room6_count == 1:
        if room7_count == 1 and room3_count >= 1:
            print('---------------------------------------------------------------------')
            print('You escaped the beast... but he is still lurking...')
            print(f'You have {player_health} health')
    print('---------------------------------------------------------------------')
    print('You look around this room a little bit...')
    print('You don\'t see much except for this)
    
#Room 7
def room7():
    global room3_count
    global room7_count
    global player_health
    global gold_count
    room7_count += 1 
    print('---------------------------------------------------------------------')
    print('You have entered room 7')
    if room3_count >= 1 and room7_count >= 1:
        print('The beast is here! And he looks hungry!')
        if 'Sword of the Cave' not in inventory:
            print('You dont have a weapon to fight him! You have to run!')
            player_health -= 25
            print('You take 25 damage trying to escape!')
            direction = input('Which direction would you like to run? (N/E/W)').upper()
            if direction == 'N':
                room6()
            elif direction == 'E':
                room5()
            elif direction == 'W':
                room8()
        elif 'Sword of the Cave' in inventory:
            print('---------------------------------------------------------------------')
            'The beast is here! Luckily you have a weapon to fight him off!'
            fight_beast()
            'Finally! You can get out of this cave without having to worry...'
            direction = input('Which direction would you like to go? (N/E/W)').upper()
            if direction == 'N':
                room6()
            elif direction == 'E':
                room5()
            elif direction == 'W':
                room8()
            else:
                print('You can\'t go that way! The beast caught up to you...')
                direction = input('Which direction would you like to go? (N/E/W)').upper()
                if direction == 'N':
                    room6()
                elif direction == 'E':
                    room5()
                elif direction == 'W':
                    room8()
    elif room3_count == 0 and room7_count >= 1:
        print('---------------------------------------------------------------------')
        print('This room is eerie... It has weird cave paintings of a large beast...')
        print('You look around a little bit and find some gold on the ground!')
        gold_count += 10
        print(inventory)
        direction = input('Which direction would you like to go? (N/E/W)').upper()
        if direction == 'N':
            room6()
        elif direction == 'E':
            room5()
        elif direction == 'W':
            room8()
        else:
            direction = input('Which direction would you like to go? (N/E/W)').upper()
            if direction == 'N':
                room6()
            elif direction == 'E':
                room5()
            elif direction == 'W':
                room8()
#Room 8 
def room8():
    global room8_count
    global room7_count
    global room3_count
    global player_health
    room8_count += 1 
    if room7_count == 1 and room3_count >= 1:
        print('---------------------------------------------------------------------')
        print('You escaped the beast... but he is still lurking...')
        print(f'You have {player_health} health')
    print('You look around this room a little bit... There isn\'nt much')
    print('You feel close to escaping this nightmare...')
    print('You see 4 doors going 4 different directions.')
    direction = input('Which way would you like to go? (N/E/S/W').upper()
    if direction == 'N':
        room6()
    elif direction == 'E':
        room7()
    elif direction == 'W':
        room4()
    elif direction == 'S':
        exit_game()
    else:
        print('You can\'t go that way...')
        direction = input('Which direction would you like to go? (N/E/W)').upper()
        if direction == 'N':
            room6()
        elif direction == 'E':
            room7()
        elif direction == 'W':
            room4()
        elif direction == 'S':
            exit_game()
        
    


display_map()

    










