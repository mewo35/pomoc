time_seconds = int(input("Zadejte čas v sekundách: "))
hours = time_seconds // 3600
minutes = (time_seconds % 3600) // 60
seconds = time_seconds % 60
print("                              ")
print(f"{time_seconds} sekund odpovídá {hours} hod, {minutes} min a {seconds} s.")
print(f"Digitální formát času: {hours:02d}:{minutes:02d}:{seconds:02d}")