jmeno = input("Zadej své jméno: ")
spolupracovníci = {"Petr", "Jana", "Karel", "Eva", "Marek"}
nadřízený = {"Petr", "Eva", "Honza"}
def pozdrav():
    print(f"Ahoj {jmeno}")
    print(f"Spolupracovníci: {spolupracovníci}")
    print(f"Nadřízený: {nadřízený & spolupracovníci}")
pozdrav()

