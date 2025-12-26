class Category():
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({
            'amount': amount,
            'description': description
        })
    
    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({
                'amount': -amount,
                'description': description
            })
            return True
        else:
            return False

    def get_balance(self):
        balance = 0
        for tran in self.ledger:
            balance += tran['amount']
        return balance

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount,f"Transfer to {category.name}")
            category.deposit(amount,f"Transfer from {self.name}")
            return True
        else: 
            return False

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        title = self.name.center(30, "*")
        message = title + "\n"
    
        for entry in self.ledger:
            desc = entry['description'][:23]
            amt_str = f"{entry['amount']:.2f}"
            spaces = " " * (30 - len(desc) - len(amt_str))
            message += f"{desc}{spaces}{amt_str}\n"

        message += f"Total: {self.get_balance():.2f}"
        return message

def create_spend_chart(categories):
    spends = []
    total = 0
    for cat in categories:
        spent = sum(-item["amount"] for item in cat.ledger if item["amount"] < 0)
        spends.append(spent)
        total += spent

    percentages = [(int(spent / total * 100) // 10) * 10 for spent in spends]

    chart = ["Percentage spent by category"]

    for i in range(100, -1, -10):
        line = f"{i:>3}| "
        for p in percentages:
            line += "o  " if p >= i else "   "
        chart.append(line)

    chart.append("    " + "-" * (3 * len(categories) + 1))

    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        line = "     "
        for cat in categories:
            if i < len(cat.name):
                line += cat.name[i] + "  "
            else:
                line += "   "
        chart.append(line)

    return "\n".join(chart)