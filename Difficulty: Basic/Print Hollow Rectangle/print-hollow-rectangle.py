n = int(input())
m = int(input())

# code here
for row in range(1,n+1):
    for col in range(1,m+1):
        if row == 1 or row == n or col == 1 or col == m:
            print("*",end="")
        else:
            print(" ", end="")
    print()