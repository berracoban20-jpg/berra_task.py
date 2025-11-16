isim =input("Adınızı giriniz")
dersort1 = int(input("1.sınav Notlarınızı girin"))
dersort2 = int(input("2.Sınav notunuzu girin"))
ort =float((dersort1 + dersort2) / 2)
print(isim, ":" , ort)
if 0 <= ort < 50:
    print("kaldınız")
elif ort >90:
    print("üstün başarıyla geçtiniz")
else:
    print("geçtiniz")
