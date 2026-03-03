#Jack Young, Homework 5, 4/7/2025

#Initialize inventory and variables
inventory = {}
item = 0
var1 = ''


        
#Exit program function 
def exit_prog():
    print('Thank you for working with the Inventory Management System')
    for key, value in inventory.items():
        print(f"{key}: {value}")

#Add item function
def add_item():
    global inventory
    global var1
    item = input('What would you like to add to the inventory? >>> ')
    amount = int(input('How many of this item would you like to add? >>> '))
    if amount < 0:
        print('You cannot have a negative amount of an item')
    elif amount >= 0:
        inventory[item] = amount
    while var1 != 'no':
        print('-------------------------------------------------------------------')
        var1 = input('Would you like to add anything else to the inventory? (Y/N) >>> ').upper()
        if var1 == 'N' or var1 == 'NO':
            break
        elif var1 == 'Y' or var1 == 'YES':
            item = input('What would you like to add to the inventory? >>> ')
            if item in inventory:
                amount = int(input('You already have some of this, how much more would you like to add?>>> '))
                inventory[item] += amount
            else:
                amount = int(input('How many of this item would you like to add? >>> '))
                inventory[item] = amount
        else:
            print('I\'m going to guess you do not want to add anything else')
            break
    


item_remove = ''
#Delete item function
def delete_item():
    global item_remove
    var2 = 'Y'
    print('-------------------------------------------------------------------')
    while var2 == 'Y' or var2 == 'YES':
        print(inventory)
        item_remove = input('What would you like to remove? >>> ')
        if item_remove in inventory:
            del inventory[item_remove]
            print('-------------------------------------------------------------------')
            var2 = input('Would you like to remove anything else? (Y/N)>>> ').upper()
        else:
            print('That item is not in your inventory')
            var2 = input('Would you like to remove anything else? (Y/N)>>> ')

#Search item function
def search_item():
    item_search = input('What item would you like to search for? >>> ')
    if item_search in inventory:
        print(f'You have {inventory[item_search]} of these in your inventory')
    elif item_search not in inventory:
        print('This item is not in your inventory')

#Define main functions - All predefined functions are used in this
def main_function():
    print('Welcome to the Inventory Management System')
    print('Would you like to Quit, Add, Search, or Remove an item from your inventory?')
    print('-------------------------------------------------------------------')
    print('1. Quit')
    print('2. Add')
    print('3. Search')
    print('4. Remove')
    choice = int(input('1/2/3/4>>> '))
    while choice != 1:
        if choice == 2:
            add_item()
        elif choice == 3:
            search_item()
        elif choice == 4:
            delete_item()
        elif choice == 1:
            exit_prog()
        print('-------------------------------------------------------------------')
        for key, value in inventory.items():
            print(f"{key}: {value}")
        print('-------------------------------------------------------------------')
        print('1. Quit')
        print('2. Add')
        print('3. Search')
        print('4. Remove')
        choice = int(input('1/2/3/4>>> '))
    


main_function()






