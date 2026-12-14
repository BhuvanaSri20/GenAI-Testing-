n1 = int(input("Enter first number: "))
n2 = int(input("Enter second number: "))
print("with for loop:")
for i in range(n1, n2 + 1):
    print(i,end = ",")
print("with while loop:")
while n1 <= n2:
    print(n1,end = ",")
    n1 += 1