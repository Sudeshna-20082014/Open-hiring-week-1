num = int(input("Enter a positive number: "))

original = num

# Reverse a number
reverse = 0
temp = num

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print("Reverse:", reverse)

# Palindrome checking
if original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")

# Prime number checking
count = 0

if num > 1:
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1

if count == 2:
    print("Prime Number")
else:
    print("Not a Prime Number")

# Armstrong number checking
temp = num
digits = len(str(num))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == original:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
