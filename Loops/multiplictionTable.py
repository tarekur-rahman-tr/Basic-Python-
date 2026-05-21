n = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
m= int(input("Enter a number to print its multiplication table using while loop: "))
j = 0
while j < 10:
    j += 1
    print(f"{m} x {j} = {m * j}")