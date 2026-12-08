sekundy = int(input("Zadejte počet sekund: "))
minuty = sekundy // 60
hodiny = minuty // 60
minuty = minuty % 60
sekund = sekundy % 60
print (f"{sekundy} sekund odpovída: {hodiny:02d} hod, {minuty:02d} min a {sekund:02d} s")
print (f"digitalní formát: {hodiny:02d}:{minuty:02d}:{sekund:02d}")
