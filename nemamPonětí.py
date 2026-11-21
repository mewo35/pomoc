import math
import random

classmates= ["Ondřej Bojko", "Jakub Fojcik", "Barbora Gašová", "Samuel Gomola", "Matěj Helt", "Tobiáš Kluz", "Adam Marek", "Petr Michalik", "Michal Mrugala", "Patrik Pohl", "Adam Prokop", "Jonáš Rajca", "Jakub Sikora", "Vít Sikora", "Šimon Šimko", "Samuel Szcerba", "Václav Szurman", "Adam Topiarz", "David Vavrys", "Dominik Wybranietz"]
classmate_numbers = {classmate: i + 1 for i, classmate in enumerate(classmates)}

print("classmates: ")
for classmates in classmates:
    print(classmates)

input_classmate = input("Enter a classmate's name to get their number: ")
if input_classmate in classmate_numbers:
    print(f"{input_classmate}'s number is: {classmate_numbers[input_classmate]}")

print("====================")

number_to_classmate = {
    number: name for name, number in classmate_numbers.items()
}

try:
    input_number = int(input("Enter a classmate's number to get their name: "))
except ValueError:
    print("Please enter a whole number.")
else:
    if input_number in number_to_classmate:
        print(f"Number {input_number} belongs to {number_to_classmate[input_number]}.")
    else:
        print("Please enter a number between 1 and 20.")
