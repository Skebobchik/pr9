price = int(input("Введите цену>>> "))
coins = [25, 10, 5, 1]
count = 0
remaining = price
i = 0
while i < len(coins):
    if remaining >= coins[i]:
        count += remaining // coins[i]
        remaining %= coins[i]
    i += 1
print(f'Минимальное количество монет для оплаты>>> {count}')

