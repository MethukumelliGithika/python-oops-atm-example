# Python OOP – Class & Object (ATM Example)

This project demonstrates the concept of **Class and Object in Python**
using a real-world **ATM system** example.

## Concept Explained
**Class** represents ATM rules and operations.
**Object** represents an individual user with their own balance.
The same class can create multiple independent objects.

## Features
Constructor (`__init__`) to initialize user data
Check account balance
Withdraw money with balance validation

## Code Overview
 `ATM` class defines common ATM behavior
Each object stores user-specific data (name, balance)
Methods operate on object data using `self`

## Sample Output1
Account Holder Name: Githika
Current Balance: 50000
Enter amount to withdraw: 25
Withdrawn: 25
Remaining Balance: 49975
## Sample Output2
Account Holder Name: Githika
Current Balance: 50000
Enter amount to withdraw: 2000000
Insufficient Balance
