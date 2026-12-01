# https://projecteuler.net/problem=48
# Self Powers

def sum_self_powers(n):            
    sum = 0                        
    for i in range(1, n + 1):      
        sum += i**i                 
    return sum                      

print(sum_self_powers(1000) % 10000000000) 
