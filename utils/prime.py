def is_prime(num):
    if num <= 1:
        return False
    else:
        prime = True

        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                prime = False
                return prime
            
        return prime