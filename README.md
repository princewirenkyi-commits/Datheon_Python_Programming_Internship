# Datheon Python Programming Internship

This repository contains the Python programs I built for the Datheon Python Programming Internship.
Each task has its own folder and can be run on its own.

## Tasks completed

| Task | Project | What it does |
|---|---|---|
| 1 | [Hangman](task1_hangman) | A word guessing game in the terminal |
| 2 | [Stock Portfolio Tracker](task2_portfolio) | Calculates the profit or loss on shares |
| 3 | [File Organizer](task3_organizer) | Sorts a messy folder without losing files |
| 4 | [Terminal Assistant](task4_chatbot) | Answers questions from a JSON file |
| 5 | [Inventory System](task5_inventory) | Tracks borrowed items and late fees |
| 6 | [Weather Advisor](task6_weather) | Shows a 3-day forecast with advice |
| 7 | [Expense Tracker](task7_expenses) | Saves expenses and makes monthly reports |
| 8 | [Sales Dashboard](task8_dashboard) | An interactive web page of sales data |

## Setup

You need Python 3.10 or newer.

```bash
git clone https://github.com/princewirenkyi-commits/Datheon_Python_Programming_Internship.git
cd Datheon_Python_Programming_Internship
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On Windows, use `python -m venv venv` and `venv\Scripts\activate` instead.
Run every command below from the main project folder.

## Task 1: Hangman

The computer picks a secret word and the player guesses one letter at a time. Six wrong guesses lose the game.

```bash
python task1_hangman/hangman.py
```

- Picks a random word of 5 to 9 letters
- Draws the gallows after each mistake
- Rejects numbers, empty input and repeated letters without taking a life

```
Word:  _ p p _ _
Wrong: z    Lives left: 5
Your guess: e
Correct!
```

Word list: [google-10000-english](https://github.com/first20hours/google-10000-english)

## Task 2: Stock Portfolio Tracker

Compares the buying price of shares with the current price and saves a report to a CSV file.

```bash
python task2_portfolio/portfolio.py
```

- Checks every symbol against a company list
- Asks again if a number is not valid
- Keeps two purchases of the same symbol as separate rows

**The prices in `prices.csv` are sample values, not real market prices.**

```
Symbol       Qty         Buy         Now      Gain
MMM           10      100.00      120.00   +20.00%
AOS            5      100.00       90.00   -10.00%

Invested 1500.00   Value 1650.00
Total gain +10.00%
```

## Task 3: File Organizer

Moves the files of a folder into categories such as Images, Documents and Code.

```bash
python task3_organizer/make_test_folder.py
python task3_organizer/organizer.py task3_organizer/test_folder --preview
python task3_organizer/organizer.py task3_organizer/test_folder
```

- The first command creates a safe test folder
- `--preview` shows where each file would go and moves nothing
- Files with the same name are renamed, never replaced
- Every move is written to `organizer_log.txt`

```
notes.pdf            ->  Documents/notes_1.pdf
                        (notes.pdf already exists)
photo.JPG            ->  Images/photo.JPG
Preview only. Nothing was moved.
Would move 10   Skipped 0   Errors 0
```

## Task 4: Terminal Assistant

Finds the saved question closest to what the user typed and gives its answer. If it is not sure, it says so.

```bash
python task4_chatbot/chatbot.py
```

- New questions go in `faq.json`, with no change to the code
- Unknown questions are saved so that answers can be added later

```
You: when do i get my certificate??
Bot: Certificates are reviewed and issued within 3-5 business days after your code review.
You: what is the moon made of
Bot: Sorry, I do not know that. Type help to see what I can answer.
You: bye
Bot: Goodbye!
```

## Task 5: Inventory System

Uses classes to manage books, magazines and digital items. Each type has its own late fee rule.

```bash
python task5_inventory/main.py
```

- Refuses to lend an item that is already borrowed
- Refuses negative prices
- Keeps an activity report

```
ID     Type          Title               Status
B-101  Book          Clean Code          Borrowed
M-201  Magazine      Science Now         Available
D-301  DigitalMedia  Python Video        Available

Returned B-101, 3 days late. Late fee: 15.00
```

## Task 6: Weather Advisor

Shows a 3-day forecast for any city with simple advice, such as "Umbrella".

```bash
python task6_weather/weather.py
python -m pytest task6_weather
```

- Handles unknown cities and internet problems with a clear message
- Reuses a saved result for 30 minutes

Weather data by [Open-Meteo](https://open-meteo.com/).

```
Paste your own output here
```

## Task 7: Expense Tracker

Saves expenses in a SQLite database, warns when a budget is crossed and draws a monthly chart.

```bash
python task7_expenses/expenses.py
```

To try it quickly, choose **5** to add sample data, then **4** and type `2026-12`.

```
Report for 2026-12
Food               400.00    80%
Travel             100.00    20%
Total              500.00
Warning: Food is 100.00 over its budget.
Chart saved to report_2026-12.png
```

## Task 8: Sales Dashboard

A web page that shows total sales, profit and orders, with two charts. Visitors can filter by region, category and product name.

```bash
streamlit run task8_dashboard/app.py
python -m pytest task8_dashboard
```

Live link: add your link here

Screenshot: add your screenshot here

## What I learned

- Write your first point here
- Write your second point here

## What I would improve

- Write one idea here

## Author

Prince Kofi Wirenkyi