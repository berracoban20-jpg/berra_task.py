"""
def taksi_ucreti(km,acilis=30,km_ucreti=20):
    return acilis + (km*km_ucreti)
print("ücret:", taksi_ucreti(5),"tl")
print("ücret gece tarifesi",taksi_ucreti(5,km_ucreti=25),"tl")
"""
"""
def market_hesaplama(**fiyatlar,indirim_miktarı=0):
    toplam=sum(fiyatlar)
    toplam-=toplam * (indirim_miktar/100)
    return toplam
print("toplam:",market_hesaplama(10,20
"""
def ortalama_hesabı(*notlar):
    ortalama =sum(notlar)/len(notlar)
    if ortalama >75:

       print("Geçtiniz!")
    elif ortalama >=60:

        print("vasat")
    else:

        print("kaldınız")
print(ortalama_hesabı(60,53,90))
