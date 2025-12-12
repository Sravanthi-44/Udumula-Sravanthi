a = int(input("Enter the value of a: "))

result = []
num = 1

for i in range(a):
    result.append(num)
    num += 2  # next odd number

print(", ".join(map(str, result)))
