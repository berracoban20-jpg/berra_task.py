
kutuphane= [ ]

def kitap_ekle():

    ad=input("Kitap adı")
    yazar=input("Yazarın adı?")
    yil=input("Kitabın yılı?")

 kitap={"ad":ad,"yazar":yazar,"yil":yil,"durum":"müsait","alan":" "}

 kutuphane.append(kitap)
 print("Kitap eklenmiştir.")

def kitaplari_listeleme():
    if not kutuphane:
        print("Kitap yoktur")
    for i in range(len(kutuphane)):
        kitap= kutuphane[i]
        print(i+1," ",kitap["ad"]," ",kitap["durum"])


def kitap_ara():
  kelime=input("Aranan kelime: ")
  bulundu =False

for kitap in kutuphane:
    if kelime in kitap["ad"]:
        print(kitap["ad"]," ",kitap["durum"])
        bulundu=True
    if not bulundu:
        print("Kitap bulunamamıştır.")


def odunc_ver():
    kitaplari_listeleme()

    sec=int(input("Hangi kitabı?(numarası):"))
    kitap=kutuphane[sec-1]

if kitap["durum"] == "Dolu":
    print("Bu kitap başka birine verilmiştir.")
    return
kisi = input("Verilecek kişinin adı nedir?:")
kitap["alan"] = kisi
print("Kitap ödünç verilmiştir.")

def iade_al():
    kisi=input("Hangi kişi iade alıyor?:")
for kitap in kutuphane:
     if kitap["alan"]== kisi:
        kitap["durum"]= "Müsait"
        kitap["alan"]= " "
        bulundu = True
        print("Kitap iade alındı.")
     if not bulundu:
         print ("Bu kullanıcı da kitap yok")


def menu():
print("1) Kitap ekle")
print("2 Kitaplarrı Listele")
print("3) Kitap Ara")
print("4 Kitap Ödünç Al")
print("5)Kitap iade al")
print("6) Çıkış")
secim= input("Seçim: ")
if secim == "1":
    kitap_ekle()
elif secim== "2":
    kitaplari_listeleme()
elif secim == "3":
    kitap_ara()
elif secim == "4":
    odunc_ver()
elif secim == "5":
    iade_al()
elif secim =="6":
    print("Program kapatıldı.")
    return
else:
    print("Geçersizdir")



