vek = int(input("Zadejte svůj věk: "))
if not(0 <= vek <= 120):
    print("Věk je neplatný.")
else:
    if vek < 6:
        kategorie = "predškolák"
        zakladni_cena = 0
    elif vek < 15:
        kategorie = "žák"
        zakladni_cena = 50
    elif vek < 19:
        kategorie = "student"
        zakladni_cena = 100
    elif vek < 65:
        kategorie = "senior"
        zakladni_cena = 50
karta = input("Máte ISIC kartu? (ano/ne): ").strip().lower()
cena_po_sleve = zakladni_cena * 0.8 if karta == "ano" else zakladni_cena
print(f"Vaše kategorie je: {kategorie}.Základní cena je {zakladni_cena} Kč. Cena po slevě je {cena_po_sleve} Kč.")