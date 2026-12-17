# Project: Expense Tracker - Installment 6
# Author: Elijah Joel P. Suarez
# Description: Menu-driven tracker that adds expenses, shows totals, and exits.


def print_banner():
    """Print the title banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the menu choices."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the goodbye message and the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Elijah Joel P. Suarez | Installment 6")
    print("=" * 40)


def get_float(prompt):
    """Repeatedly prompt the user until a valid float is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message that describes the size of an amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ")
    amount = get_float("Amount? ")
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        number = number + 1


def show_total(expenses, tax_percent, budget):
    """Print the count, the totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${total}")

    if over_budget:
        print(f"  Over budget by ${total - budget}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left} left.")
    else:
        print(f"  Within budget. ${left} left.")


def main():
    """Run the expense tracker."""
    expenses = []
    print_banner()
    name = input("What's your name? ")
    tax_percent = get_float("Tax rate %? ")
    budget = get_float("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
