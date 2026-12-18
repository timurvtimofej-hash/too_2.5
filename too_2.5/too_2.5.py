def liigaasta():
    print("Liigaasta kontroll")

    try:
        aasta = int(input("Sisesta aasta => "))  # Arvuks teisendamine
    except ValueError:
        print("Palun sisesta arv.")
        return

    if aasta <= 0:
        print("Vale aasta")
        return

    if aasta % 400 == 0 or (aasta % 4 == 0 and aasta % 100 != 0):  # Tingimus parandatud
        print("Liigaasta")
        print("Veebruaris on 29 päeva")
    else:
        print("Tavaline aasta")
        print("Veebruaris on 28 päeva")


def kütusekulu():
    print("Kütusekulu")

    try:
        km = float(input("Sisesta läbitud kilomeetrid => "))  # Sulg parandatud
        liitrid = float(input("Sisesta kulunud kütus (l) => "))
    except ValueError:
        print("Palun sisesta arv.")
        return

    if km <= 0 or liitrid <= 0:  # Kontroll lisatud
        print("Arv peab olema suurem kui 0.")
        return

    kulu = liitrid / km * 100  # Valem parandatud

    print("Kulu 100 km kohta:", round(kulu, 1), "l")

    if kulu < 5:
        print("Säästlik auto")
    elif kulu <= 8:  # Tingimus parandatud
        print("Keskmine kulu")
    else:
        print("Suur kulu")  # else parandatud


def kohviku_arve():
    print("Kohviku arve")

    try:
        summa = float(input("Sisesta arve summa => "))
    except ValueError:
        print("Palun sisesta arv.")
        return

    kaart = input("Kas sul on kliendikaart (jah/ei)? => ")

    if kaart.lower() == "jah":  # Võrdlus parandatud
        summa = summa * 0.9

    print("Maksta:", round(summa, 2), "€")

    if summa >= 30:  # Märk parandatud
        print("Saad tasuta magustoidu!")
    else:
        print("Tasuta magustoiduni on puudu", round(30 - summa, 2), "€")


# Menüü lisatud
print("Vali programm:")
print("1 - Liigaasta kontroll")
print("2 - Kütusekulu")
print("3 - Kohviku arve")

valik = input("Sisesta valik (1-3) => ")

if valik == "1":
    liigaasta()
elif valik == "2":
    kütusekulu()
elif valik == "3":
    kohviku_arve()
else:
    print("Vigane valik")

