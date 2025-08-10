
def print_factors(n): 
    for i in range(1, n + 1): 
        if n % i == 0: 
            print(f"The factors of {n} are: {i}")  



number = int(input("Enter a number: ")) 
print(print_factors(number))
