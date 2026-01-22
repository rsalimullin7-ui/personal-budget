class Transaction:
    def __init__(self, date, time, direction, category, amount, counterparty):
        self.date = date
        self.time = time
        self.direction = direction
        self.category = category
        self.amount = amount
        self.counterparty = counterparty
