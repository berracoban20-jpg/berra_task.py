kilo =float(input("Kilonuz?"))
boy =float(input("Boyunuz?"))
vke =(kilo / boy ** 2)
print(vke)
if vke<18.5:
    print("zayısınız")
elif 18.5 <= vke <= 24.9:
    print("sağlıklısın!")
elif 25 <= vke <= 29.9:
    print("şişmansın")
else:
    print("obezsin:/")
