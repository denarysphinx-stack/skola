#zakladni kalkulacka na procviceni

print("Základní kalkulačka")
while True:
    a = float(input("Zadej první číslo: "))
    b = float(input("Zadej druhé číslo: "))
    # tyhle veci se zeptaji na cisla a, b a ulozi je do promennych a, b
    operace = input("Vyber operaci (+, -, *, /, **, odm): ")

    if operace == "+":
        vysledek = a + b
    elif operace == "-":
        vysledek = a - b
    elif operace == "*":
        vysledek = a * b
    elif operace == "**":
        vysledek = a ** b
    elif operace == "odm":
        vysledek = a ** (1/b)
    elif operace == "/":
        if b == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            vysledek = a / b
    else:
        print("Neplatná operace.")
    print(f"Výsledek: {vysledek}")
#tyhle veci se zeptaji na operaci a podle toho provedou operaci a vypisi vysledek
    konec = input("Napis 'konec' pro ukončení programu, a nebo stiskni Enter pro pokračování: ")
    if konec == "konec":
        break
#tohle by melo skoncit program pokud uzivatel napise konec, jinak se program opakuje
#neco mi nejede nejde pokracovat
