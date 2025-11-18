#mencari bilangan prima yang lebih kecil dari 30

bilangan_prima = [
    n
    for n in range(2, 30)
    if all(
        n % i != 0
        for i in range(2, int(n ** 0.5)+1)
    )
]
print("Bilangan prima yang lebih kecil dari 30 adalah:")
print(bilangan_prima)