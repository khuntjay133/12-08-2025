def happynumber(n):
    while n != 1 and n != 4:
        sum = 0
        while n > 0:
            digit = n % 10
            sum += digit * digit
            n //= 10
        n = sum
    return n == 1

n = int(input("Enter a number: "))

print(happynumber(n))