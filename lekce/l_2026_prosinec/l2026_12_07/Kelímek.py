levy_kelinmek = input("Zadejte Obsah levého kelímku: ").strip()
pravy_kelinmek = input("Zadejte Obsah pravého kelímku: ").strip()

print(f"Před výměnou: Levý kelímek: {levy_kelinmek}, Pravý kelímek: {pravy_kelinmek}")
levy_kelinmek, pravy_kelinmek = pravy_kelinmek, levy_kelinmek
print(f"Po výměně: Levý kelímek: {levy_kelinmek}, Pravý kelímek: {pravy_kelinmek}")
print("V levém kelímku je nyní kofola a v pravém malinovka.")