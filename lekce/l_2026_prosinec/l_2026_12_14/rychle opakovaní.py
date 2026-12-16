POPLATEK = 30
PREZDIVKA = input("Zadejte svou přezdívku: ").strip().upper()
minuty = int(input("Zadejte počet minut: ").strip())

print(f"ssadaw", "jeste mece", "dsadawd")
print(f"ahoj : {PREZDIVKA}, zaplatíš {POPLATEK} Kč za {minuty} minut.") # JEDNODUCHE UVOZOVKY JSOU ALT + 39 '   '

vek = 18
je_student = True
ma_isic = False

if vek < 18 or (je_student and ma_isic):
    print("mas slevu na zaklade veku")

email = input("Zadejte svůj email: ").strip()
print(f"Zadal jste email: {email}")
if "@" not in email and "." not in email and " " in email:
    print("Email je neplatný.")
else: 
    print("Email je platný.")
