# Mahsulat ati: bahasi, dollarda
mahsulatlar = {"Kurtka": 50}

# Admin paroli
parol = "admin555"

# Parol kirgiziw urinisları sani
urinıs = 3
duris = False


def paroldi_tekseriw():
    global urinıs, duris

    kirgizilgen = input("Paroldi kirgiziń: ")

    if kirgizilgen == parol:
        print("Parol duris!")
        duris = True
    else:
        urinıs -= 1
        print("Parol qate!")
        print("Qalǵan urinıslar:", urinıs)


def menudi_korsetiw():
    print("\n===== MENU =====")
    print("1. Mahsulatlar")
    print("2. Mahsulat qosıw")
    print("3. Mahsulattı óshiriw")
    print("4. Shıǵıw")


def mahsulatlardi_korsetiw():
    if len(mahsulatlar) == 0:
        print("Dúkanda mahsulat joq")
    else:
        for at, baha in mahsulatlar.items():
            print(at, "-", baha, "dollar")


def mahsulat_qosiw():
    at = input("Mahsulat atın kirgiziń: ")

    if at in mahsulatlar:
        print("Bul mahsulat bar")
    else:
        baha = float(input("Mahsulat bahasın kirgiziń: "))
        mahsulatlar[at] = baha
        print("Mahsulat qosıldı!")


def mahsulat_oshiriw():
    at = input("Óshiriletuǵın mahsulat atın kirgiziń: ")

    if at in mahsulatlar:
        del mahsulatlar[at]
        print("Mahsulat óshirildi!")
    else:
        print("Bunday mahsulat joq")


# Tiykarǵı programma
while urinıs > 0 and duris == False:
    paroldi_tekseriw()

if duris == False:
    print("Sistemaǵa kiriw bloklandı")

while duris == True:
    menudi_korsetiw()
    tanlaw = input("Tanlawdı kirgiziń: ")

    if tanlaw == "1":
        mahsulatlardi_korsetiw()

    elif tanlaw == "2":
        mahsulat_qosiw()

    elif tanlaw == "3":
        mahsulat_oshiriw()

    elif tanlaw == "4":
        print("Saw bolıń!")
        duris = False

    else:
        print("Bunday san joq!")
