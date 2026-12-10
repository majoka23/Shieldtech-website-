{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "d1a433ff-a2dd-4eef-89c5-229c3492e26d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter the date (e.g., 2024-05-20):  2024-07-18\n",
      "Enter category (e.g., Food, Transport, Data):  Transport\n",
      "Enter amount (e.g., 150.50):  120\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "✅ Success! Added Transport for R120.\n"
     ]
    }
   ],
   "source": [
    "import csv\n",
    "import os\n",
    "\n",
    "\n",
    "def add_expense():\n",
    "    date = input(\"Enter the date (e.g., 2024-05-20): \")\n",
    "    category = input(\"Enter category (e.g., Food, Transport, Data): \")\n",
    "    amount = input(\"Enter amount (e.g., 150.50): \")\n",
    "    \n",
    "    \n",
    "    file_exists = os.path.isfile('expenses.csv')\n",
    "    \n",
    "    \n",
    "    with open('expenses.csv', mode='a', newline='') as file:\n",
    "        writer = csv.writer(file)\n",
    "        \n",
    "        if not file_exists:\n",
    "            writer.writerow(['Date', 'Category', 'Amount']) \n",
    "            \n",
    "        writer.writerow([date, category, amount])\n",
    "        \n",
    "    print(f\"✅ Success! Added {category} for R{amount}.\")\n",
    "\n",
    "\n",
    "add_expense()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "fea9d698-ac49-4090-bb88-fb7f8cc80ded",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "💰 Total Spent: R350.50\n"
     ]
    }
   ],
   "source": [
    "import csv\n",
    "\n",
    "\n",
    "def calculate_total():\n",
    "    total = 0\n",
    "    \n",
    "    try:\n",
    "        with open('expenses.csv', mode='r') as file:\n",
    "            reader = csv.reader(file)\n",
    "            next(reader)\n",
    "            \n",
    "            \n",
    "            for row in reader:\n",
    "                # The amoun\n",
    "                total += float(row[2])\n",
    "                \n",
    "        print(f\"💰 Total Spent: R{total:.2f}\")\n",
    "        \n",
    "    except FileNotFoundError:\n",
    "        print(\"No expenses found yet. Add an expense first!\")\n",
    "\n",
    "# 2. Call the function\n",
    "calculate_total()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "2e6f5cf7-f325-4b9e-a044-1f0f4d317702",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "--- EXPENSE TRACKER ---\n",
      "1. Add an Expense\n",
      "2. View Total Spent\n",
      "3. Quit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose an option (1-3):  1\n",
      "Enter the date (e.g., 2024-05-20):  2026-04-23\n",
      "Enter category (e.g., Food, Transport, Data):  Dats\n",
      "Enter amount (e.g., 150.50):  350\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "✅ Success! Added Dats for R350.\n",
      "\n",
      "--- EXPENSE TRACKER ---\n",
      "1. Add an Expense\n",
      "2. View Total Spent\n",
      "3. Quit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose an option (1-3):  2\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "💰 Total Spent: R700.50\n",
      "\n",
      "--- EXPENSE TRACKER ---\n",
      "1. Add an Expense\n",
      "2. View Total Spent\n",
      "3. Quit\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Choose an option (1-3):  3\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Goodbye! Keep tracking those finances.\n"
     ]
    }
   ],
   "source": [
    "# The Main Menu\n",
    "def main_menu():\n",
    "    while True:\n",
    "        print(\"\\n--- EXPENSE TRACKER ---\")\n",
    "        print(\"1. Add an Expense\")\n",
    "        print(\"2. View Total Spent\")\n",
    "        print(\"3. Quit\")\n",
    "        \n",
    "        choice = input(\"Choose an option (1-3): \")\n",
    "        \n",
    "        if choice == '1':\n",
    "            add_expense()\n",
    "        elif choice == '2':\n",
    "            calculate_total()\n",
    "        elif choice == '3':\n",
    "            print(\"Goodbye! Keep tracking those finances.\")\n",
    "            break # This stops the loop\n",
    "        else:\n",
    "            print(\"Invalid choice. Please try again.\")\n",
    "\n",
    "# Star\n",
    "main_menu()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "759101af-0fdd-46de-a8b3-fa63c9cbc842",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
