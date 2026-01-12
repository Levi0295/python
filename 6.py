#1
import random
fejek = random.randint(1,9) 
színek = (" zöld" , "piros" , "fekete")
szín = random.choice(színek)
if fejek == 1 and szín == " zöld":
    print("Szia Süsü")
elif fejek in (1,2,3,4):
    print(f"A {szín} sárkány gyenge")
elif fejek in (5,6,7):
    print(f"A {szín} sárkány közepes erejű")
else:
    print(f"A {szín} sárkány félelmetes")

#2
kincsek = ("arany","ezüst","semmi")
kincs = random.choice(kincsek)
kulcs = random.randint(1,5)
if kulcs < 3:
    print("A kulcs túl gyenge a láda csukva marad")
elif kincs == "semmi":
    print("A láda üres")
else:
    print(f"A láda tartalma {kincs}")

#3
karakterek = ("lovag", "kereskedő", "paraszt") 
karakter = random.choice(karakterek)
híd = random.randint(50,200)
suly = random.randint(70,120)
if híd < suly:
    print("A híd leszakadt")
elif híd >= suly and (híd-suly) <=10:
    print(f"Ha a híd recseg, de a {karakter} átér")
else:
    print(f"a {karakter} biztonságban átér")

#4
meseszamok = (3,7,9,12)
meseszam = random.choice(meseszamok)
jutalmak = ("drágakő", "arany", "ezüst") 
jutalom = random.choice(jutalmak)
if meseszam % 2 == 0:
    print(f"blablabla, a jutalmad {jutalom}")
elif meseszam in (3,9):
    print(f"Egy kisebb próba vár rád, de {jutalom} a jutalom")
else:
    print(f" Hét próbán kell keresztül menned az életedért")

#5
varázslatok = ("tűz", "víz", "föld")
varázs1 = random.choice(varázslatok)
varázs2 = random.choice(varázslatok)
if varázs1 == "tűz" and varázs2 == "föld" or varázs1 == "víz" and varázs2 == "tűz" or varázs1 == "föld" and varázs2 == "víz":
    print("Az első varázsló győzött")
elif varázs1 == varázs2:
    print("A varázslók nem bírtak egymással")
else:
    print("A második varázsló gyözött")
    