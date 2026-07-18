# 💰 Expense Tracker

A simple command-line expense tracker built in Python. Log daily expenses by category and see a summary of where your money is going.

## Features

- Add expenses with category, amount and an optional note
- View all recorded expenses
- See a summary — total spend and category-wise breakdown with percentages
- Data is saved to a local JSON file, so it persists between runs

## Tech Stack

- Python 3
- Built-in `json` module for data storage
- Built-in `datetime` module for timestamps

No external libraries needed — runs with just Python installed.

## How to Run

1. Clone the repository:
```bash
git clone https://github.com/abhishekjadon/expense-tracker.git
cd expense-tracker
```

2. Run the script:
```bash
python expense_tracker.py
```

3. Follow the on-screen menu to add expenses, view them, or see a summary.

## Example

```
Expense Tracker
1. Add expense
2. View all expenses
3. Show summary
4. Exit

Choose an option (1-4): 1
Category (e.g. Food, Travel, Books): Food
Amount (₹): 150
Note (optional): Lunch
Added ₹150.00 under 'Food'.
```

## Project Structure

```
expense-tracker/
│
├── expense_tracker.py   # Main script
└── README.md            # Project documentation
```

Note: `expenses.json` is created automatically the first time you add an expense — it's not included in the repo since it's user-generated data.

## Developer

**Abhishek Jadon**
- 📧 abhishek.zadon@gmail.com
- 🔗 [LinkedIn](https://www.linkedin.com/in/jadon-abhishek)
- 💻 [GitHub](https://github.com/abhishekjadon)
