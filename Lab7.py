#Jack Young, Lab 6a, 2/28/2025


import numpy as np

def add1(data):
    i = 0
    while i != len(data):
        data[i] += 1 
        i += 1
    return data

def sqrt(data):
    i = 0 
    while i != len(data):
        data[i] = np.sqrt(data[i])
        i += 1
    return data

def average(data):
    sum = 0
    for i in data:
        sum += i 
    avg = sum / len(data)
    return avg

def median(data):
    sorted(data)
    length = len(data)
    if length % 2 == 1:
        return data[length // 2]
    else:
        return data[length//2]
    
data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 1000]
print("Data:", data)

data = add1(data)
print("Add1(Data):", data)

data = sqrt(data)
print("Sqrt(Data):", data)

print("Average(Data):", average(data))
print("Median(Data):", median(data))


print("Data:", data)

            







