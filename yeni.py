
import matplotlib.pyplot as plt
import numpy as np

aylar= ["oca","şub","mar","nis","may","haz"]
satislar=[120,150,180,220,260,300]

ortalama= np.mean(satislar)
maksimum= np.max(satislar)
minimum= np.min(satislar)

print(f"ortalama:{ortalama}")
print(f"en yüksek:{maksimum}")
print(f"en düşük:{minimum}")

def trend_analizi(veriler):
    artis_sayisi = 0
    for i in range(1,len(veriler)):
        if veriler[i]> veriler[i-1]:
            artis_sayisi +=1
    if artis_sayisi >= len(veriler) *0.7:
        return "yükselen trend"
    else:
        return"dengeli trend"

print(trend_analizi(satislar))