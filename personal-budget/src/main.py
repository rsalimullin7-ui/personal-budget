from budget_logic import (
    load_transactions,
    report_income_last_days,
    report_expenses_by_category,
    report_expenses_by_time
)
def print_transactions(transactions):
    for t in transactions:
        print(
            f"{t.date} {t.time} | {t.direction} | {t.category} | "
            f"{t.amount} | {t.counterparty}"
        )
def main():
    transactions = load_transactions("transactions.txt")
    while True:
        print("\n--- Персональный бюджет ---")
        print("1. Поступления за N дней")
        print("2. Затраты по категории")
        print("3. Затраты по времени")
        print("0. Выход")

        choice = input("Выберите пункт: ")

        if choice == "1":
            n = int(input("Введите N: "))
            result = report_income_last_days(transactions, n)
            print_transactions(result)
        elif choice == "2":
            category = input("Введите категорию: ")
            result = report_expenses_by_category(transactions, category)
            print_transactions(result)

        elif choice == "3":
            start = input("Время начала (HH:MM): ")
            end = input("Время конца (HH:MM): ")
            result = report_expenses_by_time(transactions, start, end)
            print_transactions(result)

        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Некорректный ввод.")


if __name__ == "__main__":
    main()
