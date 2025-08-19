#Formula n!/(k!(n-k)!)
import math

def permutate(n):
    return math.prod(range(1,n+1))

def calculate(n):
    return permutate(n) / (math.pow(permutate(int(n/2)), 2) )

print(calculate(20*2))

