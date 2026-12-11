tabulka = input("napiste mocniny, nebo nasobek: ")


if tabulka == "mocniny":
    for i in range(1, 21):
        print(f"{i**2: <10}je druhá mocnina {i: >10}")
elif tabulka == "nasobek":
    cislo = int(input("Zadejte číslo, jehož násobky chcete zobrazit: "))
    for i in range(1, 21):
        print(f"{i*cislo: <10}je násobek {i: >10}")