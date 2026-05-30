# Testovací scénáře — Správce úkolů

## Legenda

| Zkratka | Význam |
|---------|--------|
| TC | Test Case (testovací případ) |
| Pass | Test prošel |
| Fail | Test nepro šel |

---

## 1. hlavni_menu()

### TC01 — Platná volba v menu

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření, že program správně reaguje na platnou volbu v menu |
| **Vstupní podmínky** | Program je spuštěný, zobrazí se hlavní menu |
| **Kroky** | 1. Spustit program (`python main.py`) <br> 2. Počkat na zobrazení hlavního menu <br> 3. Zadat `2` a potvrdit Enterem |
| **Očekávaný výsledek** | Program zobrazí „Seznam úkolů je prázdný." a vrátí se do hlavního menu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Základní „happy path" test — ověřuje, že navigace v menu funguje |

---

### TC02 — Neplatná volba: písmeno

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření chování menu při zadání písmene místo čísla |
| **Vstupní podmínky** | Program je spuštěný, zobrazí se hlavní menu |
| **Kroky** | 1. Spustit program <br> 2. Počkat na zobrazení hlavního menu <br> 3. Zadat `a` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Neplatná volba, zkuste to znovu." a znovu zobrazí menu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Negativní test — ověřuje odolnost menu vůči nečíselnému vstupu |

---

### TC03 — Neplatná volba: číslo mimo rozsah

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření chování menu při zadání čísla, které v menu neexistuje |
| **Vstupní podmínky** | Program je spuštěný, zobrazí se hlavní menu |
| **Kroky** | 1. Spustit program <br> 2. Počkat na zobrazení hlavního menu <br> 3. Zadat `9` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Neplatná volba, zkuste to znovu." a znovu zobrazí menu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Hraniční případ — číslo `9` je validní číslo, ale v menu neexistuje; jde o jiný typ chyby než písmeno (TC02) |

---

## 2. pridat_ukol()

### TC04 — Přidání úkolu s platným názvem a popisem

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření, že úkol s vyplněným názvem a popisem je správně přidán |
| **Vstupní podmínky** | Program je spuštěný, seznam úkolů je prázdný |
| **Kroky** | 1. V hlavním menu zadat `1` a potvrdit Enterem <br> 2. Zadat název `Nakoupit` a potvrdit Enterem <br> 3. Zadat popis `Koupit mléko a chléb` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Úkol 'Nakoupit' byl přidán." a vrátí se do hlavního menu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Základní happy path pro přidávání úkolů |

---

### TC05 — Přidání úkolu s prázdným názvem

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření, že program nepřijme úkol s prázdným názvem |
| **Vstupní podmínky** | Program je spuštěný, seznam úkolů je prázdný |
| **Kroky** | 1. V hlavním menu zadat `1` a potvrdit Enterem <br> 2. Potvrdit prázdný název (stisknout Enter bez zadání textu) |
| **Očekávaný výsledek** | Program vypíše „Chyba: Název úkolu nesmí být prázdný!" a znovu vyzve k zadání názvu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Negativní test validace — ověřuje, že prázdný název je odmítnut |

---

### TC06 — Přidání úkolu s prázdným popisem

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření, že program nepřijme úkol s prázdným popisem |
| **Vstupní podmínky** | Program je spuštěný, seznam úkolů je prázdný |
| **Kroky** | 1. V hlavním menu zadat `1` a potvrdit Enterem <br> 2. Zadat název `Nakoupit` a potvrdit Enterem <br> 3. Potvrdit prázdný popis (stisknout Enter bez zadání textu) |
| **Očekávaný výsledek** | Program vypíše „Chyba: Popis úkolu nesmí být prázdný!" a znovu vyzve k zadání názvu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Analogický test k TC05 — obě validace musí mít vlastní TC |

---

### TC07 — Přidání duplicitního úkolu

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření chování programu, když uživatel přidá úkol se stejným názvem podruhé |
| **Vstupní podmínky** | Program je spuštěný, v seznamu je úkol s názvem `Nakoupit` |
| **Kroky** | 1. V hlavním menu zadat `1` a potvrdit Enterem <br> 2. Zadat název `Nakoupit` a potvrdit Enterem <br> 3. Zadat popis `Koupit zeleninu` a potvrdit Enterem |
| **Očekávaný výsledek** | Program přidá úkol (duplicita je povolena) a vypíše potvrzení; v seznamu jsou nyní dva úkoly se stejným názvem |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Hraniční případ — program duplicitu nehlídá, tест dokumentuje toto chování |

---

## 3. zobrazit_ukoly()

### TC08 — Zobrazení prázdného seznamu

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření výpisu při prázdném seznamu úkolů |
| **Vstupní podmínky** | Program je spuštěný, seznam úkolů je prázdný |
| **Kroky** | 1. V hlavním menu zadat `2` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Seznam úkolů je prázdný." |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Hraniční případ — ověřuje správné chování pro prázdný stav |

---

### TC09 — Zobrazení seznamu s úkoly

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření, že přidané úkoly jsou správně zobrazeny |
| **Vstupní podmínky** | Program je spuštěný, v seznamu jsou dva úkoly: `Nakoupit` (popis: `Mléko`) a `Uklidit` (popis: `Vysát`) |
| **Kroky** | 1. V hlavním menu zadat `1`, přidat úkol `Nakoupit` / `Mléko` <br> 2. Vrátit se do menu, zadat `1`, přidat úkol `Uklidit` / `Vysát` <br> 3. Zadat `2` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše číslovaný seznam: `1. Nakoupit - Mléko` a `2. Uklidit - Vysát` |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Happy path pro zobrazení — ověřuje formát výpisu |

---

## 4. odstranit_ukol()

### TC10 — Odstranění existujícího úkolu

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření, že platný úkol je správně odstraněn |
| **Vstupní podmínky** | Program je spuštěný, v seznamu je jeden úkol: `Nakoupit` |
| **Kroky** | 1. V hlavním menu zadat `3` a potvrdit Enterem <br> 2. Počkat na zobrazení seznamu úkolů <br> 3. Zadat `1` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Úkol 'Nakoupit' byl odstraněn." a vrátí se do menu |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Základní happy path pro mazání |

---

### TC11 — Odstranění úkolu: číslo mimo rozsah

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření chování při zadání čísla, které v seznamu neexistuje |
| **Vstupní podmínky** | Program je spuštěný, v seznamu je jeden úkol |
| **Kroky** | 1. V hlavním menu zadat `3` a potvrdit Enterem <br> 2. Počkat na zobrazení seznamu <br> 3. Zadat `99` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše chybovou hlášku a znovu vyzve k zadání čísla (nevrátí se do menu) |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Hraniční případ — ověřuje, že smyčka zůstane v odstranit_ukol() až do platné volby |

---

### TC12 — Odstranění úkolu: nečíselný vstup

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření chování při zadání písmene místo čísla úkolu |
| **Vstupní podmínky** | Program je spuštěný, v seznamu je alespoň jeden úkol |
| **Kroky** | 1. V hlavním menu zadat `3` a potvrdit Enterem <br> 2. Počkat na zobrazení seznamu <br> 3. Zadat `abc` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Chyba: Prosím zadejte platné číslo." a znovu vyzve k zadání (nevrátí se do menu) |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Negativní test — studenti tento případ často vynechávají; ověřuje zpracování ValueError |

---

### TC13 — Odstranění úkolu z prázdného seznamu

| Pole | Hodnota |
|------|---------|
| **Popis** | Ověření chování, když uživatel zvolí mazání a seznam je prázdný |
| **Vstupní podmínky** | Program je spuštěný, seznam úkolů je prázdný |
| **Kroky** | 1. V hlavním menu zadat `3` a potvrdit Enterem |
| **Očekávaný výsledek** | Program vypíše „Seznam úkolů je prázdný." a vrátí se do hlavního menu bez výzvy k zadání čísla |
| **Skutečný výsledek** | |
| **Stav** | |
| **Poznámky** | Hraniční případ — bez tohoto testu by chybějící ochrana prázdného seznamu mohla projít bez povšimnutí |
