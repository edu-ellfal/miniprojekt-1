"""
Projekt 1: Personlig citatbank
Ett menybaserat program för att hantera citat med filhantering.
"""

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

    if citat.strip() == "" or forfattare.strip() == "":
        print("Citat eller författare kan inte vara tomt.")
        return False

    nytt_citat = f"\"{citat}\" - {forfattare}"
    citatlista.append(nytt_citat)
    print("Citat tillagt!")
    return True


def slumpa_citat(citatlista):
    if not citatlista:
        print("Inga citat att visa.")
        return

    citat = random.choice(citatlista)
    print("\nSlumpmässigt citat:")
    print(citat.strip())


# === HUVUDPROGRAM ===

def huvudprogram():
    filnamn = "citat.txt"
    citatlista = ladda_citat_fran_fil(filnamn)

    while True:
        print("\n--- CITATBANK ---")
        print("1. Visa alla citat")
        print("2. Lägg till nytt citat")
        print("3. Visa slumpmässigt citat")
        print("4. Avsluta")

        val = input("Välj: ")

        if val == "1":
            visa_alla_citat(citatlista)

        elif val == "2":
            if lagg_till_citat(citatlista):
                spara_citat_till_fil(citatlista, filnamn)

        elif val == "3":
            slumpa_citat(citatlista)

        elif val == "4":
            print("Programmet avslutas.")
            break

        else:
            print("Ogiltigt val, försök igen.")


# Starta programmet
if __name__ == "__main__":
    huvudprogram()