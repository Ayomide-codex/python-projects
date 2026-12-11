import csv
import datetime
import os
import pandas as pd

FILENAME = "expenses.csv"
SUMMARY_FILENAME = "summary.csv"
COLUMNS = ["date", "category", "description", "amount"]

def add_expense(filename, date, category, description, amount):
    file_exists = os.path.exists(filename)
    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(COLUMNS)
        writer.writerow([date, category, description, amount])

def load_expenses(filename):
    if not os.path.exists(filename):
        return pd.DataFrame(columns=COLUMNS)
    return pd.read_csv(filename)

def total_spent(df):
    if len(df) == 0:
        return 0.0
    return float(df["amount"].sum())

def spent_by_category(df):
    if len(df) == 0:
        return {}
    return df.groupby("category")["amount"].sum().to_dict()

def biggest_expense(df):
    if len(df) == 0:
        return None
    position = df["amount"].idxmax()
    return df.loc[position, "description"]

def save_summary(df, filename):
    if len(df) == 0:
        return False
    totals = df.groupby("category")["amount"].sum().reset_index()
    totals.to_csv(filename, index=False)
    return True

def show_summary(df):
    if len(df) == 0:
        print("No expenses recorded yet.")
        return
    print("Total spent: " + str(round(total_spent(df), 2)))
    print("By category:")
    totals = spent_by_category(df)
    for category in totals:
        print("  " + category + ": " + str(round(totals[category], 2)))
    print("Biggest expense: " + str(biggest_expense(df)))

def get_amount():
    while True:
        text = input("Amount: ")
        try:
            amount = float(text)
        except ValueError:
            print("That is not a number. Try again.")
            continue
        if amount <= 0:
            print("The amount must be more than zero.")
            continue
        return amount

def get_date():
    while True:
        text = input("Date as YYYY-MM-DD (press Enter for today): ").strip()
        if text == "":
            return datetime.date.today().isoformat()
        try:
            return datetime.date.fromisoformat(text).isoformat()
        except ValueError:
            print("Use the format YYYY-MM-DD, for example 2026-12-11.")

def main():
    while True:
        print("")
        print("1. Add an expense")
        print("2. Show summary")
        print("3. Show all expenses")
        print("4. Save summary to " + SUMMARY_FILENAME)
        print("5. Quit")
        choice = input("Choose 1 to 5: ")

        if choice == "1":
            date = get_date()
            category = input("Category (for example Food, Transport): ").strip().title()
            description = input("Description: ").strip()
            if category == "" or description == "":
                print("Category and description cannot be empty.")
                continue
            amount = get_amount()
            add_expense(FILENAME, date, category, description, amount)
            print("Expense added.")
        elif choice == "2":
            show_summary(load_expenses(FILENAME))
        elif choice == "3":
            df = load_expenses(FILENAME)
            if len(df) == 0:
                print("No expenses recorded yet.")
            else:
                print(df.to_string(index=False))
        elif choice == "4":
            if save_summary(load_expenses(FILENAME), SUMMARY_FILENAME):
                print("Summary saved to " + SUMMARY_FILENAME)
            else:
                print("Nothing to save yet.")
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()