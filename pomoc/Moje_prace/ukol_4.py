#Zadejte celé číslo (0-255): 173
#Zadejte počet bitů: 16

#--------------------------------------
#Soustava                       Hodnota
#--------------------------------------
#Desítková (DEC)                    173
#Dvojková (16bit BIN)          10101101
#Osmičková (OCT)                    255
#Šestnáctková (HEX)                  AD
#--------------------------------------
#Kapacita 16 bitů:       65_536 hodnot
#Rozsah (bez znaménka):  0 až 65_535

full_number = int(input("Zadejte celé číslo (0-255): "))
count_bits = int(input("Zadejte počet bitů: "))

print("                                      ")
print("--------------------------------------")
print(f"Soustava                       Hodnota")
print("--------------------------------------")
print(f"Desítková (DEC)                    {full_number}")
print(f"Dvojková (16bit BIN)          {full_number:8b}")
print(f"Osmičková (OCT)                    {full_number:o}")
print(f"Šestnáctková (HEX)                  {full_number:X}")
print("--------------------------------------")
print(f"Kapacita 16 bitů:       {2**16:_} hodnot")
print(f"Rozsah (bez znaménka):  0 až {2**16 - 1:_}")



