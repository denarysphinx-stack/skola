cislo_1 = float(input("Zadejte první číslo: "))
cislo_2 = float(input("Zadejte druhé číslo: "))
operace = input("Zadejte operaci (+, -, *, /): ").strip()

match operace:
    case "+" | "plus":
        vysledek = cislo_1 + cislo_2
    case "-" | "minus":
        vysledek = cislo_1 - cislo_2
    case "*" | "krat":
        vysledek = cislo_1 * cislo_2
    case "/" | "deleno":
        if cislo_2 != 0:
            vysledek = cislo_1 / cislo_2
        else:
            print("Chyba: Dělení nulou není povoleno.")
            exit()
    case _:
        print("Neplatná operace.")
        exit()

print(f"Výsledek: {vysledek}")