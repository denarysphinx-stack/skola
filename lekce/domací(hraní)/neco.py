#zakladni kalkulacka na procviceni

print("Základní kalkulačka")
a = float(input("Zadej první číslo: "))
b = float(input("Zadej druhé číslo: "))
operace = input("Vyber operaci (+, -, *, /): ")
while True:
    if operace == "+":
        vysledek = a + b
    elif operace == "-":
        vysledek = a - b
    elif operace == "*":
        vysledek = a * b
    elif operace == "/":
        if b == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            vysledek = a / b
    else:
        print("Neplatná operace.")
    print(f"Výsledek: {vysledek}")

    konec = input("Napis 'konec' pro ukončení programu, a nebo stiskni Enter pro pokračování: ")
    if konec == "konec":
        break
#neco mi nejede nejde pokracovat
#co to je s tim gitem tohle pisu abych to mohl znova poslat na tem git
