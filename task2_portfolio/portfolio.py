"""Compare the buying price of shares with the current (sample) price."""
import csv
import math
from pathlib import Path

FOLDER = Path(__file__).parent
COMPANY_FILE = FOLDER / "companies.csv"
PRICE_FILE = FOLDER / "prices.csv"
REPORT_FILE = FOLDER / "portfolio_summary.csv"


def load_companies():
    """Return a dictionary: symbol -> company name."""
    with open(COMPANY_FILE, newline="", encoding="utf-8") as file:
        return {row["Symbol"]: row["Security"] for row in csv.DictReader(file)}


def load_prices():
    """Return a dictionary: symbol -> price now."""
    with open(PRICE_FILE, newline="", encoding="utf-8") as file:
        return {row["symbol"]: float(row["price"]) for row in csv.DictReader(file)}


def ask_number(message):
    """Keep asking until the user types a number above 0."""
    while True:
        try:
            value = float(input(message))
        except ValueError:
            print("Please type a number.")
            continue
        if value > 0 and math.isfinite(value):
            return value
        print("It must be more than 0.")


def ask_symbol(companies, prices):
    """Return a valid symbol, or None when the user types done."""
    while True:
        symbol = input("\nSymbol (or done): ").strip().upper()
        if symbol == "DONE":
            return None
        if symbol not in companies:
            print(f"'{symbol}' is not in the company file. Try again.")
        elif symbol not in prices:
            print(f"There is no price for {symbol} in prices.csv. Try again.")
        else:
            print(companies[symbol])
            return symbol


def gain_percent(invested, value):
    return (value - invested) / invested * 100


def make_holding(symbol, quantity, buy, now):
    """Return one purchase with its calculated values."""
    invested = quantity * buy
    value = quantity * now
    return {
        "symbol": symbol,
        "quantity": quantity,
        "buy": buy,
        "now": now,
        "invested": invested,
        "value": value,
        "gain": gain_percent(invested, value),
    }


def totals(holdings):
    """Add everything up first, then calculate the percentage once."""
    invested = sum(item["invested"] for item in holdings)
    value = sum(item["value"] for item in holdings)
    return {"invested": invested, "value": value, "gain": gain_percent(invested, value)}


def print_table(holdings, total):
    print(f"\n{'Symbol':<8}{'Qty':>8}{'Buy':>12}{'Now':>12}{'Gain':>10}")
    for item in holdings:
        print(
            f"{item['symbol']:<8}{item['quantity']:>8g}{item['buy']:>12.2f}"
            f"{item['now']:>12.2f}{item['gain']:>+9.2f}%"
        )
    print(f"\nInvested {total['invested']:.2f}   Value {total['value']:.2f}")
    print(f"Total gain {total['gain']:+.2f}%")


def save_report(holdings, total):
    """Write one row for each purchase and one total row."""
    columns = ["symbol", "quantity", "buy", "now", "invested", "value", "gain"]
    money = ["buy", "now", "invested", "value", "gain"]
    with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        for row in [*holdings, {"symbol": "TOTAL", **total}]:
            rounded = {name: f"{row[name]:.2f}" for name in money if name in row}
            writer.writerow({**row, **rounded})
    print(f"Saved to {REPORT_FILE.name}")


def main():
    try:
        companies = load_companies()
        prices = load_prices()
    except FileNotFoundError as error:
        print(f"File not found: {error.filename}")
        return

    print("Stock Portfolio Tracker (sample prices, not live prices)")
    print("Symbols with a price:", ", ".join(prices))

    holdings = []
    while True:
        symbol = ask_symbol(companies, prices)
        if symbol is None:
            break
        quantity = ask_number("Quantity: ")
        buy = ask_number("Buying price: ")
        holdings.append(make_holding(symbol, quantity, buy, prices[symbol]))

    if not holdings:
        print("No shares were added, so there is no report.")
        return

    total = totals(holdings)
    print_table(holdings, total)
    save_report(holdings, total)

if __name__ == "__main__": 
    main()