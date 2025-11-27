import random 

print("=== КАМЕНЬ НОЖНИЦЫ БУМАГА И БУТЫЛКА ЛИМОНАДА ЦУ Е ФА ===")
print ("0 камень")
print("ножницы")
print("бумага")


choices = ["камень", "ножницы", "бумага"]


player_choice = int(input("ТВОЙ ВЫБОР (1-3): ")) - 1
computer_choice = random.randint(0, 2)


print(f"\nТЫ ВЫБРА: {choices[player_choice]} ")
print(f"Компьетер выбрал: {choices[computer_choice]}")

if player_choice == computer_choice:
    print("НИЧЬЯ")
elif (player_choice == 0 and computer_choice == 1) or \
     (player_choice == 1 and computer_choice == 2) or \
     (player_choice == 2 and computer_choice == 0): 
    print("ПОБЕДИЛ ОУДЖИ БИГ ТЕЙСТИ СПЕШИАЛ МАТЬ ТВОЮ С ДВОЙДЫМ СЫРОМ")
else: 
    print("ПОБЕДИЛ КОМПУТЕР")
