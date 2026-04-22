num = int(input("Введите натуральное число >>> "))
original = num
count_3 = 0
last_digit = num % 10
count_last = 0
count_even = 0
sum_gt5 = 0
product_gt7 = 1
count_0_5 = 0
has_gt7 = False

while num > 0:
    digit = num % 10

    if digit == 3:
        count_3 += 1

    if digit == last_digit:
        count_last += 1

    if digit % 2 == 0:
        count_even += 1

    if digit > 5:
        sum_gt5 += digit

    if digit > 7:
        product_gt7 *= digit
        has_gt7 = True

    if digit == 0 or digit == 5:
        count_0_5 += 1

    num //= 10

if not has_gt7:
    product_gt7 = 1

print(count_3)
print(count_last)
print(count_even)
print(sum_gt5)
print(product_gt7)
print(count_0_5)