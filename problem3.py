a = int(input("Enter the value of a: "))
if a % 2 == 0:
    limit = a - 1
else:
    limit = a
result = []
num = 1

for i in range(limit):
    result.append(num)
    num += 2

print(", ".join(map(str, result)))
