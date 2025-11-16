""""
class Ucus:
    havayolu ="THY"


ucus1 = Ucus
print(ucus1.havayolu)

class UcusProgram():
    havayolu="Pegasus"

    def __init__(self,kod,kalkis,varis,sure,kapasite):
        self.kod =kod
        self.kalkis=kalkis
        self.varis =varis
        self.sure=sure
        self.kapasite=kapasite

ucus2 = UcusProgram("TK127","ANK","MZF",60,120)
print(ucus2.kalkis)


"""
from fontTools.ttLib.tables.BitmapGlyphMetrics import BitmapGlyphMetrics
"""

class Araclar:
    def __init__(self, marka,renk):
        self.marka=marka
        self.renk=renk

arabalar = Araclar("BMW","MAVİ")
print(arabalar.marka,arabalar.renk)


"""

""""
class Ucus:
    havayolu ="THY"


ucus1 = Ucus
print(ucus1.havayolu)
"""
""""""
class UcusProgram():

    def __init__(self,kod,kalkis,varis,sure,kapasite,yolcu):
        self.kod =kod
        self.kalkis=kalkis
        self.varis =varis
        self.sure=sure
        self.kapasite=kapasite
        self.yolcu=yolcu
    def anons_yap(self):
        return "{} sefer sayılı {}-{} ucusumuz {} dakika surecektir.".format(self.kod,self.kalkis,self.varis,self.sure)


    def koltuk_sayısı_güncelleme(self):
        return self.kapasite - self.yolcu

    def bilet_satisi(self,bilet_adedi=1):
        if self.yolcu + bilet_adedi <= self.kapasite:
            self.yolcu += bilet_adedi
            self.koltuk_sayısı_güncelleme()
            return "{} adet bilet satılmıştır, kalan koltuk sayısı {}".format(bilet_adedi,self.koltuk_sayısı_güncelleme())
        else:
            print("işlem gerçekleştirilemedi,yetersiz koltuk sayısı")

    def bilet_iptali(self,bilet_adedi):
        if self.yolcu >= bilet_adedi:
            self.yolcu -= bilet_adedi
            self.koltuk_sayısı_güncelleme()
            print("{} kadar bilet iptal edilmiştirr, güncel koltuk sayısı{}".format(bilet_adedi,self.koltuk_sayısı_güncelleme()))
            print("İşlem gerçekleştirilemedi,iptal ediecek kadar yolcu yok")


ucus3 = UcusProgram("TK123","ANK","MZF",60,120,60)

print(ucus3.bilet_iptali(10))

"""


