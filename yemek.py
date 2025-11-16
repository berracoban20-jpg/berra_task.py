class yemek():
    isim= "ÇİÇEK LOKANTASI"
    def __init__(self,ad,fiyat,kategori,malzeme_sayisi,hazirlanma_suresi):
        self.ad = ad
        self.fiyat=fiyat
        self.kategori=kategori
        self.malzeme_sayisi=malzeme_sayisi
        self.hazirlanma_suresi=hazirlanma_suresi
        self.sipariş_adedi =0
        self.toplam_kazanc=0


    def siparis_al(self,adet=1):
        self.sipariş_adedi += adet
        kazanc = adet * self.fiyat
        self.toplam_kazanc += kazanc
        return "{} ' den {} adet sipariş alındı,Kazanç {} tl".format(self.ad,adet,kazanc)

    def hazirlanma_suresi_güncelle(self,yeni_sure):
        eski_sure = self.hazirlanma_suresi
        self.hazirlanma_suresi = yeni_sure
        return "{} için hazırlanma suresi {} ' dan {} ' ya güncellendi.".format(self.ad,eski_sure,yeni_sure)
    def fiyat_artırma(self,artis_miktarı):
        eski_fiyat =self.fiyat
        self.fiyat +=artis_miktarı

        return "{} fiyatı {} 'den {} ' ye yükseldi.".format(self.ad,eski_fiyat,self.fiyat)
    def fiyat_azalt(self,azaltma_miktarı):
        eski_fiyat = self.fiyat
        self.fiyat -=azaltma_miktarı
        return "{} fiyatı {}' den {} ' ye azaldı".format(self.ad,eski_fiyat,self.fiyat)

yemek1 = yemek("pizza",45,"Fastfood",4,25)


print(yemek1.siparis_al(10))
print(yemek1.hazirlanma_suresi_güncelle(30))
print(yemek1.fiyat_artırma(10))
print(yemek1.fiyat_azalt(10))

getattr(gitgit)