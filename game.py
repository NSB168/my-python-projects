# Импортируем библеотеку рандом
import random
import sqlite3

conn = sqlite3.connect("game.db")
cursor = conn.cursor()

# Тут написать магазин нада если че
cursor.execute("SELECT golda FROM players WHERE name = 'Киря'")
result = cursor.fetchall()

if len(result) > 0:
    golda = result[0][0]
    print(f"Загружено золото из сохранения: {golda}")
else:
    golda = 0
    cursor.execute("INSPECT INTO players (name, golda) VALUES ('Киря', 0)")
    conn.commit()


# Cоздаем 2 класса наш персонаж, и монстр
class Player:
    def __init__(self, name, damage):
        self.name = name
        self.hp = 100
        self.damage = damage

    def take_damage(self, amount):
        self.hp -= amount
        print(f"{self.name} Получил {amount} урона! Осталось хп {self.hp}")


class Monster:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def take_damage(self, amount):
        self.hp -= amount
        print(f"Монстр {self.name} получил {amount} урона. Осталось {self.hp} hp")


# Основыне данные которые нужны до цикла
print("⚔️ Битва Началась! ⚔️")
hero_hits = 0
zeliye = 3
raund = 1

# Создаем персонажа
hero = Player("Киря", 10)

# ГЛАВНЫЙ ЦИКЛ ИГРЫ
while True:
    print(f"\n🥊--- раунд {raund} ---🥊")
    monster = Monster("Zombie", 50 + (raund * 10), 5 + (raund * 2))
    skeletron = Monster("Скеелетрон", 100 + (raund * 20), 20 + (raund * 4))
    raund += 1

    # ЦИКЛ БОЯ
    while hero.hp > 0 and monster.hp > 0:
        # ЦИКЛ МЕНЮ
        while True:
            print("\nДоступные действия:")
            print("1 --- Ударить ---")
            print("2 --- Магазин ---")
            print(f"3 --- Выпить зелье (Всего: {zeliye}) ---")
            print(f"  --- Твоя голдааа: {golda} --- ")

            choice = input("Выберите цифру: ")

            # чем глубже лес if else if else, делаем распределение выбора
            if choice == "1":
                # Фича с усталостью для баланса
                hero_hits = random.randint(1, 10)

                if hero_hits == 10:
                    print("Бля я заебался этой 2 метровой хуйней махать!!")
                    damage_from_hero = random.randint(1, 5)
                    hero_hits = 0
                else:
                    damage_from_hero = random.randint(5, 20)

                monster.take_damage(damage_from_hero)

                # Выходим из меню чтобы пошел ход монстра
                break

            elif choice == "2":
                print("--- МАГАЗИН ---")
                cursor.execute("SELECT id, item_name, price FROM shop")
                shop_items = cursor.fetchall()

                # Выводим их на экран
                for item in shop_items:
                    print(f"{item[0]}. {item[1]} - {item[2]} золота")

                print(f"\nУ тебя сейчас {golda} золота.")
                print("0. Выйти из магазина")

                # Спрашиваем выбор
                buy_choice = input("Выбери номер товара для покупки: ")

                if buy_choice == "0":
                    print("Ты вышел из магазина.")

                # Проверяем, что ввели правильную цифру
                elif buy_choice.isdigit() and 1 <= int(buy_choice) <= len(shop_items):
                    selected_item = shop_items[int(buy_choice) - 1]
                    item_name = selected_item[1]
                    item_price = selected_item[2]

                    if golda >= item_price:
                        golda -= item_price

                        # Сохраняем в базу
                        cursor.execute(
                            f"UPDATE players SET golda = {golda} WHERE name = 'Киря'"
                        )
                        cursor.execute(
                            f"INSERT INTO inventory (player_name, item_name) VALUES ('Киря', '{item_name}')"
                        )
                        conn.commit()

                        print(f"✅ Ты купил {item_name} за {item_price} золота!")
                        print(f"Остаток золота: {golda}")
                    else:
                        print("❌ У тебя недостаточно золота!")

                else:
                    print("Нет такого товара!")

                input("\nНажми Enter, чтобы вернуться в меню...")

                # Выходим из меню выбора, чтобы монстр не ударил
                break

            elif choice == "3":
                if zeliye > 0:
                    zeliye -= 1
                    hero.hp += 30
                    print(
                        f"Ты вылечил себя на: 30 хп, твои хп {hero.hp}, твои оставшееся зелья: {zeliye}"
                    )
                    break  # Выходим из меню (монстр бьет в ответ)
                else:
                    print("Нема зелек((")

            else:
                print("Нет такой команды!")

        # --- ЭТОТ КОД ВЫПОЛНЯЕТСЯ ПОСЛЕ ВЫХОДА ИЗ МЕНЮ ---

        # Проверка жив ли монстр после удара
        if monster.hp <= 0:
            print("ЕЕЕЕ ПОБЕДААА!!")
            golda += random.randint(100, 1000)
            print(f"Ты получил золото: {golda}")
            cursor.execute(f"UPDATE players SET golda = {golda} WHERE name = 'Киря'")
            conn.commit()
            #  выходим из цикла боя идем в начало главного цикла на новый раунд
            break

        # Если монстр жив он бьет в ответ
        damage_from_zombie = random.randint(5, 15)
        hero.take_damage(damage_from_zombie)

        # Проверка жив ли герой
        if hero.hp <= 0:
            print("Ну все пиздец ты умер")
            # выходим из цикла боя
            break

    # Если умер герой то нужно выйти из бесконечной игры
    if hero.hp <= 0:
        conn.close()
        break
