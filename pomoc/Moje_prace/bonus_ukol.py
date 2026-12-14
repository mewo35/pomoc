#Zadejte počet účastníků exkurze: 26
#Zadejte vzdálenost cíle jedním směrem (km): 85
#Zadejte spotřebu mikrobusu (l/100 km): 7.5
#Zadejte cenu paliva za litr (Kč): 38.90

#=== KALKULACE ŠKOLNÍ EXKURZE ===
#Počet mikrobusů (po 8 místech): 4
#Balení vod (po 6 ks):           5 (rezerva: 4 ks)
#Trasa tam i zpět:               170.0 km
#Celková spotřeba všech vozů:    51.00 l
#Celkové náklady na palivo:      1983.90 Kč
#Příspěvek na 1 účastníka:       76.30 Kč

Excurze = int(input("Zadejte počet účastníků exkurze: "))
Vzdalenost = float(input("Zadejte vzdálenost cíle jedním směrem (km): "))
Spotreba = float(input("Zadejte spotřebu mikrobusu (l/100 km): "))
Cena_paliva = float(input("Zadejte cenu paliva za litr (Kč): "))

APACITA_MIKROBUSU = 8
BALENI_VOD = 6


print("                              ")
print("=== KALKULACE ŠKOLNÍ EXKURZE ===")
pocet_mikrobusu = (Excurze + APACITA_MIKROBUSU - 1) // APACITA_MIKROBUSU
print(f"Počet mikrobusů (po {APACITA_MIKROBUSU} místech): {pocet_mikrobusu}")
pocet_balenivod = (Excurze + BALENI_VOD - 1) // BALENI_VOD
rezerva_vod = pocet_balenivod * BALENI_VOD - Excurze
print(f"Balení vod (po {BALENI_VOD} ks):           {pocet_balenivod} (rezerva: {rezerva_vod} ks)")
trasa = Vzdalenost *2 
print(f"Trasa tam i zpět:               {trasa} km")
print(f"Celková spotřeba všech vozů:    {trasa * Spotreba / 100:.2f} l")
celkove_naklady = trasa * Spotreba / 10 * Cena_paliva / 4
print(f"Celkové náklady na palivo:      {celkove_naklady:.2f} Kč")
prinos_na_ucastnika = celkove_naklady / Excurze
print(f"Příspěvek na 1 účastníka:       {prinos_na_ucastnika:.2f} Kč")