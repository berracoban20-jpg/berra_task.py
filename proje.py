import random

dizi= []
for i in range(0,10):
    dizi.append(random.randint(1,100))

print(dizi)
print(f"en büyük sayı ={max(dizi)}")
print(f"en küçük sayı ={min(dizi) }")
print(f"toplam={sum(dizi) }")
print(f"ortalama={sum(dizi) / len(dizi) }")

