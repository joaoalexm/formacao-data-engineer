# Python 06 - Menu Calculator

## Goal

Create an interactive calculator that performs basic arithmetic operations while validating user input.

## Input

The program asks the user for:

- a first numeric value
- a second numeric value
- an arithmetic operation
- whether another calculation should be performed

Numeric values can contain decimals.

## Operations

The calculator supports:

    1 - Addition
    2 - Subtraction
    3 - Multiplication
    4 - Division

## Validation

The program:

- rejects invalid numeric input
- accepts only valid menu options
- prevents division by zero
- validates whether the user wants to perform another calculation
- continues running until the user chooses to stop

## Example

    Enter the first number: 10
    Enter the second number: 5
    1 - Addition
    2 - Subtraction
    3 - Multiplication
    4 - Division
    Select operation (1/2/3/4): 4
    The result of division is: 2.0
    Do you want to perform another calculation? (yes/no): no
    Thank you for using the calculator. Goodbye!

## Concepts practiced

- functions
- reusable input validation
- try/except
- while loops
- match/case
- conditional logic
- arithmetic operations
- division-by-zero handling
- program flow control

## How to run

    python main.py

## What I learned

I practiced separating repeated input validation into reusable functions, using match/case to handle menu options, controlling nested loops, validating user choices, and handling division by zero safely.
