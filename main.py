class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def __str__(self):
        title = self.name.center(30, "*") + "\n"
        items = ""

        for entry in self.ledger:
            description = entry["description"][:23]
            amount = f"{entry['amount']:.2f}"[:7]
            items += f"{description:<23}{amount:>7}\n"

        total = f"Total: {self.get_balance():.2f}"
        return title + items + total

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        total = 0
        for record in self.ledger:
            total += record["amount"]
        return total

    def transfer(self, amount, other_cat):
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {other_cat.name}")
            other_cat.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()


def create_spend_chart(categories):
    title = "Percentage spent by category\n"

    spent_amounts = []
    total_spent = 0

    for category in categories:
        spent = 0
        for entry in category.ledger:
            if entry["amount"] < 0:
                spent += -entry["amount"]
        spent_amounts.append(spent)
        total_spent += spent

    percentages = []
    for spent in spent_amounts:
        percent = int((spent / total_spent) * 100)
        percentages.append((percent // 10) * 10)

    chart = title

    for value in range(100, -1, -10):
        chart += f"{value:>3}| "
        for percent in percentages:
            if percent >= value:
                chart += "o  "
            else:
                chart += "   "
        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        chart += "     "
        for category in categories:
            if i < len(category.name):
                chart += category.name[i] + "  "
            else:
                chart += "   "
        if i != max_len - 1:
            chart += "\n"

    return chart


def main():
    food = Category("Food")
    food.deposit(1000, "initial deposit")
    food.withdraw(10.15, "groceries")
    food.withdraw(15.89, "restaurant and more food for dessert")

    clothing = Category("Clothing")
    clothing.deposit(500, "initial deposit")
    clothing.withdraw(25.55, "t-shirt")
    clothing.withdraw(100.00, "jeans")

    auto = Category("Auto")
    auto.deposit(1000, "initial deposit")
    auto.withdraw(15.00, "fuel")
    auto.withdraw(200.00, "repair")

    food.transfer(50, clothing)

    print(food)
    print()
    print(clothing)
    print()
    print(auto)
    print()
    print(create_spend_chart([food, clothing, auto]))


if __name__ == "__main__":
    main()