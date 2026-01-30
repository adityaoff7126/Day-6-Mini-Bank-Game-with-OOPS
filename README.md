Mini Bank Account Program (Python)

Overview
This is a simple console-based banking system written in Python using Object-Oriented Programming (OOP).
The program allows a user to create a bank account and perform basic banking operations interactively.

Features
- Create a bank account with a user name
- Deposit money into the account
- Withdraw money with insufficient balance check
- Check current account balance
- Menu-driven infinite loop until user exits

Concepts Used
- Classes and Objects
- Constructor (__init__)
- Methods
- Conditional statements
- Loops
- User input handling

How the Program Works
1. User enters their name.
2. A Bank_Account object is created with initial balance 0.
3. A menu is shown repeatedly:
   - Deposit money
   - Withdraw money
   - Check balance
   - Exit program
4. Based on user choice, the corresponding method is executed.

Class Description

Class: Bank_Account

Attributes:
- name → account holder name
- balance → account balance (default = 0)

Methods:
- deposit(amount) → adds money to balance
- withdraw(amount) → removes money if sufficient balance exists
- check_balance() → displays current balance

How to Run
1. Save the file as bank.py
2. Run using:
   python bank.py
3. Follow on-screen instructions.

Example Output
Enter your name: Aditya
Options:

1. Deposit
2. Withdraw
3. Check Balance
4. Exit

Choose an option (1-4): 1
Enter amount to deposit: 500
Hello Aditya, you have deposited $500. Your new balance is $500.

Limitations
- No PIN or password security
- Balance resets when program closes
- No input validation for negative values

Possible Upgrades
- Add PIN-based authentication
- Password strength checking
- Save account data using files
- Multiple user accounts
- Exception handling for invalid inputs

Purpose
This project is designed to help beginners understand Python OOP concepts using a real-world example.
