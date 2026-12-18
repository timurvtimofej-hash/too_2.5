
# Valime programmi
print("Vali programm:")
print("1 - Liigaasta kontroll")
print("2 - Kütusekulu")
print("3 - Kohviku arve")

try:
    valik = int(input("Sisesta valik (1-3) => "))

    # 1. Liigaasta kontroll
    if valik == 1:
        print("Liigaasta kontroll")

        try:
            aasta = int(input("Sisesta aasta => "))  # Teisendame arvuks

            if aasta <= 0:
                print("Vale aasta")
            elif aasta % 400 == 0 or (aasta % 4 == 0 and aasta % 100 != 0):  # Parandame tingimuse
                print("Liigaasta")
                print("Veebruaris on 29 päeva")
            else:
                print("Tavaline aasta")
                print("Veebruaris on 28 päeva")

        except ValueError:
            print("Palun sisesta arv.")

    # 2. Kütusekulu
    elif valik == 2:
        print("Kütusekulu")

        try:
            km = float(input("Sisesta läbitud kilomeetrid => "))
            liitrid = float(input("Sisesta kulunud kütus (l) => "))

            if km <= 0 or liitrid <= 0:  # Kontrollime sisendit
                print("Kilomeetrid ja liitrid peavad olema suuremad kui 0")
            else:
                kulu = liitrid / km * 100  # Parandame valemi

                print("Kulu 100 km kohta:", round(kulu, 1), "l")

                if kulu < 5:
                    print("Säästlik auto")
                elif kulu <= 8:  # Parandame tingimuse
                    print("Keskmine kulu")
                else:  # Parandame süntaksit
                    print("Suur kulu")

        except ValueError:
            print("Palun sisesta arv.")

    # 3. Kohviku arve
    elif valik == 3:
        print("Kohviku arve")

        try:
            summa = float(input("Sisesta arve summa => "))
            kaart = input("Kas sul on kliendikaart (jah/ei)? => ")

            if kaart.lower() == "jah":  # Parandame tingimuse
                summa = summa * 0.9

            print("Maksta:", round(summa, 2), "€")

            if summa >= 30:  # Parandame võrdlusmärgi
                print("Saad tasuta magustoidu!")
            else:  # Lisame kooloni
                print("Tasuta magustoiduni on puudu",
                      round(30 - summa, 2), "€")

        except ValueError:
            print("Palun sisesta arv.")

    else:
        print("Vigane valik")

except ValueError:
    print("Palun sisesta number 1, 2 või 3.")
