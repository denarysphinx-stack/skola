cislo = int(input("Zadejte celé číslo (0-255): "))
bit = int(input("Zadejte počet bitů: "))
#tady zadam cisla
cara = "-" * 40
print(cara)
#prikaz na caru
print(f"{'Soustava':<30}{'Hodnota':>10}")
print(cara)
print(f"{'Desítková (DEC)':<30}{cislo:>10d}")
print(f"{'Dvojková (BIN)':<30}{cislo:>10b}")
print(f"{'Osmičková (OCT)':<30}{cislo:>10o}")
print(f"{'Šestnáctková (HEX)':<30}{cislo:>10X}")
print(cara)
print(f"kapacita 16 bitu: {2**16:_} hodnot")
print(f"rozsah (bez znaménka): 0 až {2**16-1:_}")
# a zbytek je jen printovani a formatovani, aby to vypadalo hezky
