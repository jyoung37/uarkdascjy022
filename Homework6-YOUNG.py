#Jack Young, Homework 6, 4/28/2025

import random
import time
from Trainer import Trainer


# Constants
WILD_POKEMON_LIST_SIZE = 25


def read_file(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file if line.strip()]


def char_input_check():
    while True:
        input_char = input("Please enter either 'y' or 'n': ").strip().lower()
        if input_char in ('y', 'n'):
            return input_char
        print("Invalid input. Please enter 'y' or 'n'.")


def generate_pokemon_encounter(poke_list):
    return random.choice(poke_list)


def pokemon_fight(poke_opponent):
    global player
    print("Your Pokemon:")
    for i in range(player.get_num_pokemon()):
        pokemon = player.get_pokemon(i)
        if pokemon:
            print(f"{i + 1}) {pokemon}")
    print('---------------------------------------------------------------------------------------')
    poke_input = int(input("Which Pokemon would you like to use? (Enter the number): "))
    poke_user = player.get_pokemon(poke_input - 1)
    while poke_user is None:
        print("This slot is empty. Please choose a valid Pokemon.")
        for idx in range(player.get_num_pokemon()):
            pokemon = player.get_pokemon(idx)
            if pokemon:
                print(f"{idx + 1}) {pokemon}")
        poke_input = int(input("Which Pokemon would you like to use? (Enter the number): "))
        poke_user = player.get_pokemon(poke_input - 1)

    print(f"You have started a fight with {poke_opponent} using {poke_user}!")
    print('---------------------------------------------------------------------------------------')

    win_lose = random.randint(0, 1)

    if win_lose == 1:
        print(f"{poke_user} defeated {poke_opponent}!")
        print('---------------------------------------------------------------------------------------')
        print("Would you like to catch the defeated Pokemon?")
        catch = char_input_check()

        if catch == 'y':
            if player.has_pokemon_space():
                inventory = player.get_inventory()
                if inventory[0] > 0 or inventory[1] > 0:
                    print('---------------------------------------------------------------------------------------')
                    print("What item would you like to use to catch the Pokemon?")
                    print(f"1) Poke Ball ({inventory[0]})")
                    print(f"2) Ultra Ball ({inventory[1]})")

                    item_choice = int(input("Choose 1 or 2: "))

                    if item_choice == 1 and inventory[0] > 0:
                        print(f"You used the Poke Ball and caught {poke_opponent}!")
                        print('---------------------------------------------------------------------------------------')
                        player.use_item(0)
                        player.add_pokemon(poke_opponent)
                    elif item_choice == 2 and inventory[1] > 0:
                        print(f"You used the Ultra Ball and caught {poke_opponent}!")
                        player.use_item(1)
                        player.add_pokemon(poke_opponent)
                    else:
                        print("Invalid choice or not enough balls. The Pokemon escaped.")
                else:
                    print("You don't have any Poke Balls or Ultra Balls to catch the Pokemon...")
            else:
                print("You don't have enough space for another Pokemon...")
        else:
            print("You walked away from the fainted Pokemon...")

    else:
        print(f"{poke_user} fainted!")
        inventory = player.get_inventory()
        if inventory[2] > 0:
            print("Would you like to use a Revive?")
            revive_choice = char_input_check()
            if revive_choice == 'y':
                player.use_item(2)
                print(f"{poke_user} has been revived!")
            else:
                player.remove_pokemon(poke_input - 1)
        else:
            print("You don't have any Revives...")
            player.remove_pokemon(poke_input - 1)


def generate_item_encounter():
    items = ["Poke Ball", "Ultra Ball", "Revive"]
    return random.choice(items)


def main():
    global player
    #Read in pokemon list as a variable, start game loop and introduction
    pokemon_list = read_file('/Users/jyoung/Documents/PokemonList.txt')
    print("Game loop starting...")
    print('Welcome to Hoenn! You are about to embark on your Pokemon Adventure!')
    print('---------------------------------------------------------------------------------------')
    #Get player name and Starter pokemon, call player as an instance of Trainer class
    player_name = input("Please enter your Trainer name: ").strip()
    print('Starter Pokemon:')
    print('1) Treecko')
    print('2) Mudkip')
    print('3) Torchic')
    starter_choice = 0
    while True:
        starter_choice = int(input('Which pokemon would you like as your starter? '))
        if starter_choice == 1:
            starter_pokemon = 'Treecko'
            print('You chose Treecko!')
            break
        elif starter_choice == 2:
            starter_pokemon = "Mudkip"
            print('You chose Mudkip!')
            break
        elif starter_choice == 3:
            starter_pokemon = "Torchic"
            print('You chose Torchic')
            break
        else: 
            print('That is an invalid input. Please choose 1, 2, or 3...')

    player = Trainer(name = player_name, starter = starter_pokemon)

        
    still_playing = True

    while still_playing:
        print('---------------------------------------------------------------------------------------')
        item = generate_item_encounter()
        print(f"You've come across a {item}!")
        print("Would you like to keep this item?")
        keep_item = char_input_check()

        item_mapping = {"Poke Ball": 0, "Ultra Ball": 1, "Revive": 2}
        item_index = item_mapping[item]

        if keep_item == 'y':
            if player.add_item(item_index):
                player.get_inventory()[item_index] += 1
                print(f"You picked up one {item}!")
                print('---------------------------------------------------------------------------------------')
            else:
                print("You don't have enough room for this item.")
                print('---------------------------------------------------------------------------------------')
        else:
            print(f"You walked away from the {item}.")
            print('---------------------------------------------------------------------------------------')

        # Take random steps
        num_steps = random.randint(1, 10)
        for i in range(1, num_steps + 1):
            step_text = "step" if i == 1 else "steps"
            print(f"You've taken {i} {step_text}.")

        # Encounter wild Pokemon
        print('---------------------------------------------------------------------------------------')
        wild_pokemon = generate_pokemon_encounter(pokemon_list)
        print(f"You've encountered a wild {wild_pokemon}!")
        print(f"Would you like to battle {wild_pokemon}?")
        fight_pokemon = char_input_check()
        if fight_pokemon == 'y':
            print('---------------------------------------------------------------------------------------')
            pokemon_fight(wild_pokemon)
        else:
            print(f"You ran away from {wild_pokemon}.")

        # Print player stats
        try:
            player.print_stats()
        except TypeError:
            print("Error printing stats: trainer name is not set properly.")

        # Check if player can still continue
        if player.get_num_pokemon() == 0:
            print("You have no Pokemon left! Game over.")
            break

        # Ask to continue playing
        print("Do you want to keep playing?")
        input_char = char_input_check()
        if input_char == 'n':
            still_playing = False

        # Save current game state
        player.write_file('Homework6-Outcome.txt')

    # Save final outcome file
    output_filename = f"player-{int(time.time())}.txt"
    print(f"Saving to file: {output_filename}")
    player.write_file(output_filename)


if __name__ == "__main__":
    main()

  
