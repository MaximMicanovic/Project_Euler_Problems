#Amicable numbers

def divisible(n):
    divisible = []

    for i in range(1, int(n/2)+1):
        if(n % i == 0):
            divisible.append(i)

    return divisible


def ami(n):

    calc = sum(divisible(n))
    if(calc == n):
        return False

    calc = sum(divisible(calc))
    if(n == calc):
        return True
    else:
        return False

amicable_numbers = []
for i in range(1, 10000):
    if(ami(i)):
        amicable_numbers.append(i)

print(amicable_numbers)
print(sum(amicable_numbers))
