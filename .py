import random

# === FILHANTERING ===

def ladda_citat_fran_fil(filnamn):
    try:
        with open(filnamn, "r", encoding="utf-8") as fil:
            return fil.readlines()
    except FileNotFoundError:
        return []


def spara_citat_till_fil(citatlista, filnamn):
    with open(filnamn, "w", encoding="utf-8") as fil:
        for citat in citatlista:
            fil.write(citat + "\n")


# === FUNKTIONER ===

def visa_alla_citat(citatlista):
    if not citatlista:
        print("Inga citat sparade ännu.")
        return

    for i, citat in enumerate(citatlista, start=1):
        print(f"{i}. {citat.strip()}")


def lagg_till_citat(citatlista):
    citat = input("Skriv citatet: ")
    forfattare = input("Skriv författare: ")

    if not citat or not forfattare:
        print("Får inte vara tomt!")
        return False

    citatlista.append(f"\"{citat}\" - {forfattare}")
    return True


def slumpa_citat(citatlista):
    if not citatlista:
        print("Inga citat att visa.")
        return

    print(random.choice(citatlista).strip())


def ta_bort_citat(citatlista):
    visa_alla_citat(citatlista)
    try:
        index = int(input("Vilket nummer vill du ta bort? ")) - 1
        borttaget = citatlista.pop(index)
        print(f"Tog bort: {borttaget.strip()}")
        return True
    except:
        print("Fel val.")
        return False


def redigera_citat(citatlista):
    visa_alla_citat(citatlista)
    try:
        index = int(input("Vilket nummer vill du redigera? ")) - 1
        nytt = input("Skriv nytt citat: ")
        citatlista[index] = nytt
        print("Uppdaterat!")
        return True
    except:
        print("Fel val.")
        return False


def sok_citat(citatlista):
    sok = input("Sök efter: ").lower()
    resultat = [c for c in citatlista if sok in c.lower()]

    if not resultat:
        print("Inga träffar.")
    else:
        for c in resultat:
            print(c.strip())


def statistik(citatlista):
    if not citatlista:
        print("Ingen data.")
        return

    langsta = max(citatlista, key=len)
    kortaste = min(citatlista, key=len)

    print(f"Antal citat: {len(citatlista)}")
    print(f"Längsta: {langsta.strip()}")
    print(f"Kortaste: {kortaste.strip()}")


# === HUVUDPROGRAM ===

def huvudprogram():
    filnamn = "citat.txt"
    citatlista = ladda_citat_fran_fil(filnamn)

    while True:
        print("\n--- CITATBANK ---")
        print("1. Visa alla citat")
        print("2. Lägg till citat")
        print("3. Slumpa citat")
        print("4. Ta bort citat")
        print("5. Redigera citat")
        print("6. Sök citat")
        print("7. Statistik")
        print("8. Avsluta")

        val = input("Välj: ")

        if val == "1":
            visa_alla_citat(citatlista)

        elif val == "2":
            if lagg_till_citat(citatlista):
                spara_citat_till_fil(citatlista, filnamn)

        elif val == "3":
            slumpa_citat(citatlista)

        elif val == "4":
            if ta_bort_citat(citatlista):
                spara_citat_till_fil(citatlista, filnamn)

        elif val == "5":
            if redigera_citat(citatlista):
                spara_citat_till_fil(citatlista, filnamn)

        elif val == "6":
            sok_citat(citatlista)

        elif val == "7":
            statistik(citatlista)

        elif val == "8":
            print("Hejdå!")
            break

        else:
            print("Fel val.")


if __name__ == "__main__":
    huvudprogram()