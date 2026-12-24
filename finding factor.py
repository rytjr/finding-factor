a, b = map(int, input().split())

result = 0

for i in range(1, 10000):
    if a < i:
        print(0)
        break

    if a % i == 0:
        result += 1
    
    if b == result:
        print(i)
        break

