jmeno = input("Zadej své jméno: ").strip()
prijmeni = input("Zadej své příjmení: ").strip()
trida = input("Zadej svou třídu: ").strip().upper()

cele_jmeno_velke = f"{jmeno.upper()} {prijmeni.upper()}"
login = f"{jmeno[0].lower()}{prijmeni.lower()}"

email = f"{login}@pseool.com"
pocet_pismen = len(jmeno) + len(prijmeni)
print(f"Email: {email}")
print(f"Počet písmen: {pocet_pismen}")
cara = "=" * 38
print("\n" + cara)
print(f"{('SKOLNí VIZITKA'): ^40}") #alt + 94
print (cara)
print (f"Jméno a příjmení: {cele_jmeno_velke}")
print (f"Třída: {trida}")
print (f"Školní login: {login}")
print (f"Školní email: {email}")
print (f"Počet písmen: {pocet_pismen}")
print (cara)
    