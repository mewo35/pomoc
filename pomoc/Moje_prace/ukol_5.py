#Zadejte délku pokoje v metrech: 5.0
#Zadejte šířku pokoje v metrech: 4.0
#Zadejte výšku stropu v metrech: 2.6
#Zadejte cenu za 1 litr barvy bez DPH (Kč): 145.0

#==========================================
#       ROZPOČET MALOVÁNÍ MÍSTNOSTI        
#==========================================
#Plocha stropu:                    20.00 m²
#Plocha 4 stěn:                    46.80 m²
#Natíraná plocha (2 vrstvy):      133.60 m²
#------------------------------------------
#Spotřeba barvy:                    17.81 l
#Cena bez DPH:                   2582.93 Kč
#Cena celkem s DPH (21 %):       3125.35 Kč
#==========================================

lenght_room = float(input("Zadejte délku pokoje v metrech: "))
width_room = float(input("Zadejte šířku pokoje v metrech: "))
height_ceiling = float(input("Zadejte výšku stropu v metrech: "))
price_per_liter = float(input("Zadejte cenu za 1 litr barvy bez DPH (Kč): "))

print("                                          ")
print("===========================================")
print("        ROZPOČET MALOVÁNÍ MÍSTNOSTI        ")
print("===========================================")
print("Plocha stropu:                    ", f"{lenght_room * width_room:.2f}", "m²")
print("Plocha 4 stěn:                    ", f"{2 * (lenght_room + width_room) * height_ceiling:.2f}", "m²")
painted_area = round((lenght_room * width_room) + (2 * (lenght_room + width_room) * height_ceiling), 2)
print("Natíraná plocha (2 vrstvy):      ", f"{painted_area * 2:.2f}", "m²")
paint_consumption = round((painted_area * 2) / 7.5, 2)
print("-------------------------------------------") 
print("Spotřeba barvy:                    ", f"{paint_consumption:.2f}", "l")
print("Cena bez DPH:                   ", f"{paint_consumption * price_per_liter:.2f}", "Kč")
print("Cena celkem s DPH (21 %):       ", f"{(paint_consumption * price_per_liter) * 1.21:.2f}", "Kč")
print("===========================================")
