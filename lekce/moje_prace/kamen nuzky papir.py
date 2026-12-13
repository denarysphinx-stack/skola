import random

print("tohle je hra kámen, nůžky, papír")
while True:
    moznost = ["kámen", "nůžky", "papír"]
    hrac = input("vyber si kámen, nůžky nebo papír: ")
    pocitac = random.choice(moznost)
#vybíraní kamen, nuzky nebo papir 
    print("počítač vybral: " + pocitac)
    print("hráč vybral: " + hrac)
#tisknuti toho co vybral počítač a hráč
    konec = input("chceš hrát znovu? (ano/ne): ")
    if konec == "ne":
        break
    else:
        continue
#opakovani hry pokud hrac chce