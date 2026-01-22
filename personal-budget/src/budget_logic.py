from models import Transaction
from utils import heap_sort
def load_transactions(filename):
    transactions = []
    try:
        with open(filename, encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(";")
                date, time, direction, category, amount, counterparty = parts
                transactions.append(
                    Transaction(date, time, direction, category,
                                int(amount), counterparty)
                )
    except FileNotFoundError:
        print("Ошибка: файл не найден.")
    return transactions
def report_income_last_days(transactions, days):
    incomes = [t for t in transactions if t.direction == "income"]
    heap_sort(
        incomes,
        lambda t: (t.date, t.amount)
    )
    return incomes[-days:][::-1]
def report_expenses_by_category(transactions, category):
    expenses = [
        t for t in transactions
        if t.direction == "expense" and t.category == category
    ]
    heap_sort(
        expenses,
        lambda t: (t.date, -ord(t.counterparty[0]), t.amount)
    )
    return expenses[::-1]
def report_expenses_by_time(transactions, start, end):
    result = []
    for t in transactions:
        if t.direction == "expense" and start <= t.time <= end:
            result.append(t)
    heap_sort(
        result,
        lambda t: (t.amount, -ord(t.counterparty[0]))
    )
    return result[::-1]
