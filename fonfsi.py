""""
 
def isim(name):
    print(name)

isim("berra")
"""
from fontTools.misc.textTools import hexStr
from numpy.ma.core import append

""""
def toplama(a,b):
    print(a+b)
toplama(5,6)
"""
"""
def topla(a,b)
    return a+b
print(topla(2,3))
"""
""""
def topla(*args):
    toplam=0
    for sayı in args:
        toplam+=sayı
    return print(toplam)
topla(1,2,3,4)
"""


"""
def bilgiler(**bilgilerim):
    print(bilgilerim)

bilgiler(ad="berra",soyad="çoban")
"""


"""
def my_function(x):
    return 5*x
print(my_function(5))
"""


"""
def hesap_makinesi():
    while True:

        sayi1=int(input("İlk sayıyı giriniz"))
        sayi2=int(input("İknci sayıyı girin"))
        islem=input("Yapmak istediğiniz işlemi girin (+,-,*,/):")
        if islem== "q":
            break

        elif islem== "+":
            print("Sonuç:",sayi1 + sayi2)
        elif islem == "-":
            print("Sonuç:",sayi1-sayi2)
        elif islem== "/":
            print("Sonuç:",sayi1/sayi2)

hesap_makinesi()
"""
"""
def kahve_yap(*malzemeler,**ozellikler):
    print("Kahve malzemeleri:",malzemeler)
    print("Özellikleri:",ozellikler)
    return f"{ozellikler.get('boyut', 'orta')} boy {ozellikler.get('tur','Türk kahve')}"
siparis= kahve_yap("süt", "şeker","tarcin" )

print(siparis)
"""
"""
def kahve_yap(*malzeme,**ozellikler):
    boyut= ozellikler.get("boyut","orta")
    tur= ozellikler.get ("tur","Türk kahvesi")

    if malzeme:
        etiket_yazisi= " " + " ".join([m+ "li"for m in malzeme])
    else:
        etiket_yazisi =""

    return f"{boyut} boy {tur} {etiket_yazisi} Hazır"
print(kahve_yap("süt","tarcin", tur="latte"))
"""
"""
def polindrom_control(metin):
    temiz_metin=" "

    for karakter in metin:
        if karakter.isalpha():
            temiz_metin += karakter.lower()

    uzunluk =len(temiz_metin)
    for i in range(uzunluk //2):
        if temiz_metin[i] != temiz_metin[uzunluk-1-i]:
            return False
    return "Bu bir polinom sayı"
"""""
"""
def asal_sayılar_listesi(başlangic,bitis_sayisi):
    if bitis_sayisi < 2:
        return "İkiden küçük asal sayı yok"
    
    asal_mi=[True] *(bitis_sayisi+ 1)
    asal_mi[0] = asal_mi[1] = False
    
    for i in range(2,int(bitis_sayisi ** 0.5 + 1):
        if asal_mi[i]:
            for j in range(i*i,bitis_sayisi +1,i):
                asal_mi[j]=False
    asallar = []
    
    for in in range(max(2,baslangic),bitis_sayisi +1):
        if asal_mi[i]:
    """
def buyuk_ve_kucuk_sayi(sayilar):
    if len(sayilar) == 0:
        return None

    en_buyuk= sayilar[0]
    en_kucuk =sayilar[0]

    for sayi in sayilar:
        if sayi > en_buyuk:
            en_buyuk = sayi

        if sayi < en_kucuk:
            en_kucuk = sayi

    return en_buyuk , en_kucuk
liste =[ 5,10,-5,3,9]
en_buyuk , en_kucuk  = buyuk_ve_kucuk_sayi(liste)
print("En büyük:", en_buyuk)
print("En küçük:", en_kucuk)


































