
num = int(float(input("Enter a decimal number: ")))
binary = ""

if num == 0:
    binary = "0"

while num > 0:
    deci = num % 2
    binary = str(deci) + binary
    num = num // 2

print(f"The binary is {binary}")