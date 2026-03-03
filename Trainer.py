import copy
class Trainer:
    # class member variables
    # set the maximum for the array sizes, and number of items that can be held
    POKEMON_MAX = 5
    ITEM_MAX = 5
    INVENTORY_MAX = 3

    # indices of each item in the inventory array
    POKE_BALL = 0
    ULTRA_BALL = 1
    REVIVE = 2

    '''
    Name: Trainer
    Parameters: none
    Returns: none
    Purpose: Constructor. Initializes member variables.
    '''
    def __init__(self, name="Ash", starter="Mimikyu"):
        # private instance variables
        self.__name = name
        self.__pokemon = [None] * self.POKEMON_MAX
        self.__inventory = [0] * self.ITEM_MAX
        self.__pokemon[0] = starter
        # the player is given a pokemon to start, so they will have 1 pokemon to begin
        self.__num_pokemon = 1




    
    '''
    Name: Trainer
    Parameters: other_trainer, object to be copied from
    Returns: none
    Purpose: Copy constructor. Initializes member variables to other Trainer's member variables.
    '''



    '''
    Name: get_name
    Parameters: none
    Returns: string, the trainer's name
    Purpose: Gets the private name variable.
    '''
    def get_name(self):
        return self.__name



    '''
    Name: get_num_pokemon
    Parameters: none
    Returns: int, number of pokemon
    Purpose: Gets the number of Pokemon the user has.
    '''
    def get_num_pokemon(self):
        return self.__num_pokemon


        
    '''
    Name: get_item_amount
    Parameters: index: int
    Returns: int, number of specific item
    Purpose: Gets the amount of a given item the user has.
    '''
    def get_item_amount(self, index):
        if 0 <= index < self.ITEM_MAX:
            return self.__inventory[index]
        else:
            return 0



    '''
    Name: get_pokemon
    Parameters: index, int
    Returns: string, name of the pokemon at the index
    Purpose: Gets the name of a pokemon the player has.
    '''
    def get_pokemon(self, index):
        if 0 <= index < self.__num_pokemon:
            return self.__pokemon[index]
        else:
            return None


    
    '''
    Name: set_name
    Parameters: user_name: string
    Returns: none
    Purpose: Sets the name of the trainer.
    '''
    def set_name(self, user_name):
        self.__name = user_name


    
    '''
    Name: use_item
    Parameters: index, int
    Returns: none
    Purpose: Uses the item at the specified index.
    '''
    def use_item(self, index):
        if self.__inventory[index] > 0:
            self.__inventory[index] -= 1



    '''/* -------------------------------------------------
    // Name: remove_pokemon
    // Parameters: index, int
    Returns: none
    Purpose: Removes Pokemon at the specified index from lineup, and moves up the other pokemon so there's not an empty slot
    GIVEN
    '''
    def remove_pokemon(self, index):
        if 0 <= index < self.__num_pokemon:
            for i in range(index, self.POKEMON_MAX - 1):
                self.__pokemon[i] = self.__pokemon[i+1]
            self.__pokemon[self.POKEMON_MAX - 1] = None
            self.__num_pokemon -= 1
            print('Your pokemon has been taken to Professor Oak')



    '''
    Name: print_stats
    Parameters: none
    Returns: none
    Purpose: Prints the trainer's stats.
    GIVEN
    '''
    def print_stats(self):
        print("Name: " + self.__name)
        print("num_pokemon: " + str(self.__num_pokemon))
        print("Inventory: ")
        print("\t(" + str(self.__inventory[Trainer.POKE_BALL]) + ") Poke Ball(s)")
        print("\t(" + str(self.__inventory[Trainer.ULTRA_BALL]) + ") Ultra Ball(s)")
        print("\t(" + str(self.__inventory[Trainer.REVIVE]) + ") Revive(s)")
        print("Pokemon: ", end="")
        for i in range(self.__num_pokemon):
            print(f'{self.__pokemon[i]}, ', end="")
        print("\n")




    '''
    Name: write_file
    Parameters: filename: the name of the file
    Returns: none
    Purpose: Prints the trainer's stats to a file
    '''
    def write_file(self, filename):
        with open(filename, 'w') as f:
            f.write("Name: " + self.__name + "\n")
            f.write("Number of Pokemon:" + str(self.__num_pokemon) + "\n")
            f.write("inventory: \n")
            f.write("\n" + str(self.__inventory[Trainer.POKE_BALL]) + "PokeBall(s)\n")
            f.write("\n" + str(self.__inventory[Trainer.ULTRA_BALL]) + "UltraBall(s)\n")
            f.write("\n" + str(self.__inventory[Trainer.REVIVE]) + "Revive(s)\n")
            f.write("Pokemon: ")
            for i in range(self.__num_pokemon):
                f.write(self.__pokemon[i] + ", ")



    '''
    Name: has_pokemon_space
    Parameters: none
    Returns: bool, whether or not the trainer has space for another pokemon
    Purpose: Returns true if the trainer has space for another pokemon. Returns false if not.
    '''
    def has_pokemon_space(self):
        if self.__num_pokemon < self.POKEMON_MAX:
            return True
        elif self.__num_pokemon >= self.POKEMON_MAX:
            return False


    '''
    Name: add_pokemon
    Parameters: pokemonName, string, the name of the new pokemon
    Returns: none
    Purpose: Adds a pokemon to the trainer's pokemon inventory.
    '''
    def add_pokemon(self, pokemonName):
        if self.has_pokemon_space():
            for i in range(len(self.__pokemon)):
                if self.__pokemon[i] is None:
                    self.__pokemon[i] = pokemonName
                    self.__num_pokemon += 1
                    break
        elif self.has_pokemon_space == False:
            print('You do not have enough space to add this pokemon...')


    
    '''
    Name: add_item
    Parameters: index, the index of the item the trainer picked up
    Returns: bool, whether or not the item could be added
    Purpose: If the trainer has space, add an item. Otherwise don't.
    '''
    def add_item(self, index):
        if 0 <= self.__inventory[index] < self.ITEM_MAX:
            return True
        else:
            return False
        
    def get_inventory(self):
        return self.__inventory
    
    