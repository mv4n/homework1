import random
import json

wins = 0
losses = 0
FILENAME = "results.json"


def new_game():
    global wins, losses
    secret = random.randint(1, 100)
    attempts = 0

    print("Комп'ютер загадав число від 1 до 100. Спробуй відгадати!")

    while True:
        try:
            guess = int(input("Введи число: "))
        except ValueError:
            print("Введи ціле число!")
            continue

        attempts += 1

        if guess < secret:
            print("➡ Більше")
        elif guess > secret:
            print("⬅ Менше")
        else:
            print(f"Точно! Це було {secret}")
            break

    if attempts < 5:
        print("Ти переміг!")
        wins += 1
    else:
        print("Переміг комп’ютер!")
        losses += 1


def show_result():
    print(f"Результати: перемог = {wins}, поразок = {losses}")


def save_data():
    data = {"wins": wins, "losses": losses}
    with open(FILENAME, "w", encoding="utf-8") as f:
        json.dump(data, f)
    print("Дані збережено у файл.")


def load_data():
    global wins, losses
    try:
        with open(FILENAME, "r", encoding="utf-8") as f:
            data = json.load(f)
            wins = data.get("wins", 0)
            losses = data.get("losses", 0)
        print("Дані завантажено.")
    except FileNotFoundError:
        print("Файл з даними не знайдено. Починаємо з нуля.")
        wins = losses = 0


def main():
    load_data()

    while True:
        print("\n--- МЕНЮ ---")
        print("1 – Нова гра")
        print("2 – Показати результати")
        print("3 – Зберегти дані")
        print("4 – Завантажити дані")
        print("5 – Вихід")

        choice = input("Обери дію: ")

        if choice == "1":
            new_game()
        elif choice == "2":
            show_result()
        elif choice == "3":
            save_data()
        elif choice == "4":
            load_data()
        elif choice == "5":
            save_data()
            print("Вихід з гри. До зустрічі!")
            break
        else:
            print("Неправильний вибір!")


if __name__ == "__main__":
    main()
