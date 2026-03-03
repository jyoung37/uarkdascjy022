#Jack Young, Lab 9, 4/11/2025

# Lists for dates and prices
date = [""] * 1000
price = [0.0] * 1000
count = 0

# Read file name
filename = input("Enter file name >> ")

# Read and store dates and prices
#print("Enter up to 1000 date and price values")
#print("Hit control-D (or control-Z in Windows) when finished")

min_price = 10000000 
max_price = 0
days_decreased = 0 
days_increased = 0 


try:
    while True:
        # Read file
        with open(filename, 'r') as file:
            for line in file:
                file_input = line.split()
                if len(file_input) == 2:
                    date[count] = (file_input[0])
                    price[count] = (float(file_input[1]))
                    #Min and Max
                    if price[count] < min_price:
                        min_price = price[count]
                    if price[count] > max_price:
                        max_price = price[count]
                    if count > 0:
                    #Decrease or Increase
                        if price[count] > price[count - 1]:
                            days_increased += 1 
                        if price[count] < price[count - 1]:
                            days_decreased += 1
                    count += 1
            break

except EOFError:
    pass
print()

for i in range(count):
    print(date[i], price[i])

print(f'The minimum price is: {min_price}')
print(f'The maximum price is: {max_price}')
print(f'The price of Bitcoin increased {days_increased} times in 2021')
print(f'The price of Bitcoin decreased {days_decreased} times in 2021')

    
    
    
    
    
    
    
    