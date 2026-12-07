name = input("Zadejte své  křestní jméno: ").strip()
surname = input("Zadejte své příjmení: ").strip()
class_name = input("Zadejte třídu: ").strip()

print("                                      ")
print("======================================")
print("           ŠKOLNÍ VIZITKA")
print("======================================")

print(f"Jmeno a příjmení: {name.strip().upper()} {surname.strip().upper()}")
print(f"Třída:            {class_name.upper()}")
print(f"Školní login:     {surname.lower().strip()}.{name.lower().strip()}")
print(f"školní email:     {surname.lower().strip()}.{name.lower().strip()}@skola.cz")
print(f"počet písmen:     {len(name) + len(surname)}")

print("======================================")