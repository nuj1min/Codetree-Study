n = int(input())

k = 0

for i in range(1,n+1):
    for j in range(n):
        if i % 2 == 1:
            k += 1
            print(k,end = " ")
        else:
            k += 2
            print(k,end = " ")
    print()