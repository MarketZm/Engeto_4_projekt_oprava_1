def pridat_ukol(ukoly: list[dict], nazev: str, popis: str) -> list[dict]:
    """Přidá nový úkol do seznamu a vrátí aktualizovaný seznam."""
    ukoly.append({"nazev": nazev, "popis": popis})
    return ukoly


def zobrazit_ukoly(ukoly: list[dict]) -> None:
    """Zobrazí všechny úkoly v seznamu."""
    if not ukoly:
        print("\nSeznam úkolů je prázdný.")
    else:
        print("\nSeznam úkolů:")
        for i, ukol in enumerate(ukoly, 1):
            print(f"{i}. {ukol['nazev']} - {ukol['popis']}")


def odstranit_ukol(ukoly: list[dict], cislo: int) -> list[dict]:
    """Odstraní úkol na dané pozici (1-based) a vrátí aktualizovaný seznam."""
    ukoly.pop(cislo - 1)
    return ukoly


def _ui_pridat_ukol(ukoly: list[dict]) -> list[dict]:
    """UI wrapper: získá vstup od uživatele a zavolá pridat_ukol()."""
    while True:
        nazev = input("\nZadejte název úkolu: ").strip()
        if not nazev:
            print("Chyba: Název úkolu nesmí být prázdný!")
            continue

        popis = input("Zadejte popis úkolu: ").strip()
        if not popis:
            print("Chyba: Popis úkolu nesmí být prázdný!")
            continue

        ukoly = pridat_ukol(ukoly, nazev, popis)
        print(f"Úkol '{nazev}' byl přidán.")
        return ukoly


def _ui_odstranit_ukol(ukoly: list[dict]) -> list[dict]:
    """UI wrapper: zobrazí seznam, získá vstup a zavolá odstranit_ukol()."""
    zobrazit_ukoly(ukoly)
    if not ukoly:
        return ukoly

    while True:
        try:
            cislo = int(input("\nZadejte číslo úkolu, který chcete odstranit: "))
            if 1 <= cislo <= len(ukoly):
                nazev = ukoly[cislo - 1]["nazev"]
                ukoly = odstranit_ukol(ukoly, cislo)
                print(f"Úkol '{nazev}' byl odstraněn.")
                return ukoly
            else:
                print("Chyba: Úkol s tímto číslem neexistuje. Zkuste to znovu.")
        except ValueError:
            print("Chyba: Prosím zadejte platné číslo. Zkuste to znovu.")


def hlavni_menu() -> None:
    """Hlavní ovládací smyčka programu."""
    ukoly: list[dict] = []

    while True:
        print("\nSprávce úkolů - Hlavní menu")
        print("1. Přidat nový úkol")
        print("2. Zobrazit všechny úkoly")
        print("3. Odstranit úkol")
        print("4. Konec programu")

        volba = input("Vyberte možnost (1-4): ")

        if volba == "1":
            ukoly = _ui_pridat_ukol(ukoly)
        elif volba == "2":
            zobrazit_ukoly(ukoly)
        elif volba == "3":
            ukoly = _ui_odstranit_ukol(ukoly)
        elif volba == "4":
            print("\nKonec programu.")
            break
        else:
            print("\nNeplatná volba, zkuste to znovu.")


if __name__ == "__main__":
    hlavni_menu()
