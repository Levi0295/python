'''#1
import random
enpont = 0
szgpont = 0
for i in range(5):
    entipp = input("Kő, papír, olló?").lower()
    szgtipp = random.choice( ("Kő, papír, olló") )
    if entipp == szgtipp:
        print(f"Mindkettőtök tippje a(z) {entipp}")
    elif entipp == "kő" and szgtipp == "olló" or entipp == "olló" and szgtipp == "papír" or entipp == "papír" and szgtipp == "kő":
        print("Megnyerted a kört")
        enpont += 1
    else:
        print("Elveszítetted a kört")
        szgpont += 1
if enpont > szgpont:
    print("Nyertél")
elif enpont < szgpont:
    print("Vesztettél")
else:
    print("Döntetlen")'''

'''#2
szoveg = input("Írj be egy mondatot:").lower()
ujszoveg = ""
for karakter in szoveg:
    if karakter == "a": ujszoveg += "4"
    elif karakter == "e": ujszoveg += "3"
    elif karakter == "i" or karakter == "í":
        ujszoveg += "1"
    elif karakter == "o" : ujszoveg += "0"
    else: ujszoveg += karakter
print(ujszoveg)'''

'''#3
prim = True
szam = int(input("Adj meg egy egész számot:"))
if szam < 0:
    print("A szám negatív, nem prím")
elif szam == 0:
    print("A szám nulla, nem prím")
elif szam == 1:
    print("A szám egy, nem prím")
elif szam == 2:
    print("A szám kettő, prím")
else:
    for oszto in range(2, szam // 2 + 1):
        if szam % oszto == 0:
            prím = False
            break 
if prím:
    print(f"A {szam} prím")
else:
    print(f"A {szam} nem prím")'''

"""#4
import random
szamlalo=0
for perc in range(1,13):
    pulzus = random.randint(110.190)
    if pulzus < 140:
        zona = "Bemelegítő zóna"
    elif 140 <= pulzus <= 165:
        zona = "Zsírégető zóna"
    else:
        szamlalo += 1
        zona = "Anaerob zóna"
    print(f"{perc}. perc: {pulzus} bpm - {zona}")
print(f"Veszélyes zónába léptél {szamlalo} alkalommal")"""

#5
import random
hp = 300
for i in range(1,6):
    sebzes = random.randint(20,100)
    kritikus = random.randint(1,5)
    if kritikus == 5:
        sebzes = sebzes*2
    elif kritikus ==1:
        sebzes = 0
        print("melléutes")
    hp = hp-sebzes
    print(f"A hős sebzett {sebzes} hpt maradt hp: {hp}")
    if hp <= 0:
        print("Gyözelem")
        break
if hp > 0:
    print("A hős meghalt")



