jmeno = input("Zadejte své jméno: ").strip()
email = input("Zadejte svůj email: ").strip()
heslo = input("Zadejte své heslo: ").strip()
if not jmeno:
    print("bez jmena ne")
elif " " in jmeno:
    print("jmeno nesmi obsahovat mezery")
elif "@" not in email or "." not in email or " " in email:
    print("email je neplatny")
elif delka := len(heslo) < 8:
    print("heslo musi mit alespon 8 znaku")
elif jmeno.lower() == heslo.lower():
    print("heslo nesmi byt stejny jako jmeno")
else:
    print("registrace probehla uspešne")