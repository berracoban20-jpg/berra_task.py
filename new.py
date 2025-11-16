#myfavourite = ["kiraz","muz","portakal"]

#a=0

#while a< len(myfavourite):
   # print(myfavourite[a])

  #  a+=1


#my_shoping = []
#while True :
  #  urun = input("sepetinize eklemek istediğiniz ürünü giriniz.(Sepeti durdurmak için q basın)")
  #  if urun.lower() == "q":
   #     break
  #  my_shoping.append(urun)
#print("SEPETİNİZDEKİLER :" , my_shoping)




import random
bilgisayar = random.randint(1,6)
while True:
    secim = int(input("bir ile altı rasında sayı seç"))


    if secim < bilgisayar:
        print("Daha büyük bir sayı seç")
    elif secim > bilgisayar:
        print("Daha küçük bir sayı seç")
    else:
        print("Seçtiğimiz sayılar aynı!")
        break