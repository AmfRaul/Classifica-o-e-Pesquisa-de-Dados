import random 
random.seed(26)

random_numbers =[random.randint(10,50) for _ in range(10)]
random_numbers
def BuscaSequencial(array, n):
    if n == 0:
        return "inexistente"
    
    for i in range(len(array)):
        if array[i] == n:
            return i 
           

print(BuscaSequencial(random_numbers, 2))



