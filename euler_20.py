#This ones basically cheating in python
def fac(n):
    s = 1
    for i in range(n,0,-1):
        s *= i
    return s

s = str(fac(100))

lis = []

for i in s:
    lis.append(int(i))

print(sum(lis))
