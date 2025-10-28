def atvaltas():
    # Csak számok
    hes_piros=int(input("Add meg a hash kód red részét:"))
    elso_szamjegy =  hes_piros // 10
    masodik_szamajegy = hes_piros %10
    print("A vörös összetevő RGB kódja:",elso_szamjegy * 16 + masodik_szamajegy)


def atvaltas_tovabb():
    # lehetnek betűk
    hes_piros=input("Add meg a hash kód red részét:")
    if hes_piros [0].lower() == "a":
        elso_szamjegy= 10
    elif hes_piros [0].lower()== "b":
        elso_szamjegy = 11
    elif hes_piros[0].lower() == "c":
        elso_szamjegy = 12
    elif hes_piros[0].lower() == "d":
        elso_szamjegy = 13
    elif hes_piros[0].lower() == "e":
        elso_szamjegy = 14
    elif hes_piros[0].lower() == "f":
        elso_szamjegy = 15
    else:
        elso_szamjegy = int(hes_piros) // 10
    masodik_szamajegy = int(hes_piros) %10
    print("A vörös összetevő RGB kódja:",elso_szamjegy * 16 + masodik_szamajegy)