import random
numberlist = []
count = 0

for x in range (1, 10):
    numbers = random.randint(1, 50)
    numberlist.append(numbers)

print(numberlist)

for i in numberlist:
    if i > 25:
        count +=1

print('numbers > 25:', count)

total = sum(numberlist)
print(total)

maxnum = max(numberlist)
print(maxnum)
