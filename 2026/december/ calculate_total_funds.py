import math

def calculate_total_funds(account1, account2, account3, account4, account5):
    original = account1 + account2 + account3 + account4 + account5
    total = original
    
    # Check if the sum is a perfect square
    if original >= 0 and int(math.sqrt(original)) ** 2 == original:
        total += 100
    
    # Check if the sum is a prime number
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                return False
        return True
    
    if is_prime(original):
        total -= 50
    
    # Check if the sum is divisible by 7
    if original % 7 == 0:
        total += 77
    
    return total
