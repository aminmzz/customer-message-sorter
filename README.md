# Customer Message Sorter

A beginner-friendly Python project that categorizes customer messages into different inquiry types using conditional statements and functions.

## About the project

This program checks the text of each customer message and assigns it to a category based on keywords.

## Features

- Converts messages to lowercase for consistent keyword checking.
- Categorizes return requests, order inquiries, product questions, and delivery inquiries.
- Places messages that do not match those keywords into "Other inquiry".
- Uses a reusable `categorize_message()` function.

## Concepts used

- Python functions
- Conditional statements (`if`, `elif`, and `else`)
- Strings and the `.lower()` method
- Lists
- `for` loops

## How to run

1. Make sure Python 3 is installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python messagesorter.py
```

## Example output

```text
I want to return my shoes -> Return request
Where is my order? -> Order inquiry
What is the PRICE? -> Product question
When will my delivery arrive? -> Delivery inquiry
Hello! -> Other inquiry
```

## Project level

Beginner Python practice project.

## Future improvements

- Add more message categories and keywords.
- Handle punctuation and more varied customer wording.
- Allow users to enter messages interactively.
