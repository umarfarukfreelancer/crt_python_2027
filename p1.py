
n=int(input())
print("1)  left angle triangle")
for i in range(n):
    print("* "*i)


print("2) INVERTED LEFT ANGLE TRIANGLE")
for i in range(n,0,-1):
    print("* "*i)


print("3)  RIGHT ANGLE TRIANGLE")
for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)

print("4)---------------------------------")

for i in range(1,n+1):
    print(" "*(n-i)+"* "*i)
for i in range(n-1,0,-1):
    print(" "*(n-i)+"* "*i)





print("5)  hombus (diamond-like parallelogram) pattern")
for i in range(n):
    print(" " * (n - i - 1) + "* " * n)




print("6)  Butterfly Pattern")
for i in range(1, n + 1):
    print("* " * i + "  " * (n - i) * 2 + "* " * i)

for i in range(n, 0, -1):
    print("* " * i + "  " * (n - i) * 2 + "* " * i)






print("7) Hollow Diamond")

for i in range(n):
    for j in range(2 * n - 1):
        if j == n - i - 1 or j == n + i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

for i in range(n - 2, -1, -1):
    for j in range(2 * n - 1):
        if j == n - i - 1 or j == n + i - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()



print("8)  print plus symbol")
for i in range(n):
    for j in range(n):
        if i == n // 2 or j == n // 2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


print("9) symbol")
for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()




print("10) sandglass")

for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * (2 * i - 1))

for i in range(2, n + 1):
    print(" " * (n - i) + "* " * (2 * i - 1))



print("11______________________________________")
for i in range(n):
    print("* "*i)
for i in range(n,0,-1):
    print("* "*i)


print("12-----------------------------------------")
for i in range(6):
    for j in range(7):
        if (i==0 and j%3 != 0) or (i==1 and j%3==0) or (i-j==2) or (i+j==8):
            print("* ",end=" ")
        else:
            print(" ",end=" ")
    print()


print("13---------------------------------")
for i in range(n,0,-1):
    print(" "*(n-i)+"* "*i)
for i in range(2,n+1):
    print(" "*(n-i)+"* "*i)



print("-------------------------")
for i in range(n):
    print("* "*i)



print("--------------------------------------")
for i in range(n):
    if i==0 or i==n-1:
        print("* "*i)
    else:
        print("* "+" "*(n-i)+"* "*i)