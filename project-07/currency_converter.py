import requests

API_URL = "https://open.er-api.com/v6/latest/"

def clean_code(text):
    code = text.strip().upper()
    if len(code) == 3 and code.isalpha():
        return code
    return None

def fetch_rates(base_currency):
    try:
        response = requests.get(API_URL + base_currency, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.exceptions.RequestException, ValueError):
        return None

def parse_rates(data):
    if data is None:
        return None
    if data.get("result") != "success":
        return None
    return data.get("rates")

def convert_amount(amount, rates, to_currency):
    if to_currency not in rates:
        return None
    return round(amount * rates[to_currency], 2)

def format_result(amount, from_currency, converted, to_currency):
    return str(amount) + " " + from_currency + " = " + str(converted) + " " + to_currency

def get_currency(prompt):
    while True:
        code = clean_code(input(prompt))
        if code is not None:
            return code
        print("Enter a 3-letter currency code, for example USD, NGN or EUR.")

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

def main():
    print("Currency Converter")
    while True:
        print("")
        from_currency = get_currency("From currency (for example USD): ")
        to_currency = get_currency("To currency (for example NGN): ")
        amount = get_amount()

        print("Getting the latest rates...")
        rates = parse_rates(fetch_rates(from_currency))

        if rates is None:
            print("Could not get rates. Check your internet connection and the currency code, then try again.")
        else:
            converted = convert_amount(amount, rates, to_currency)
            if converted is None:
                print("The currency " + to_currency + " was not found.")
            else:
                print(format_result(amount, from_currency, converted, to_currency))
                print("Rates by Exchange Rate API: https://www.exchangerate-api.com")

        again = input("Convert another? (yes/no): ").lower()
        if again != "yes":
            print("Goodbye.")
            break

if __name__ == "__main__":
    main()