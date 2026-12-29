# Dice Counter

A command-line Python program that simulates rolling a six-sided die and reports how often each face appears.

## How It Works

1. Enter the number of rolls to simulate.
2. The program generates a random result from 1 to 6 for each roll.
3. It counts the occurrences of each face and calculates its percentage of the total rolls.

## Requirements

- Python 3

## Run

```bash
git clone https://github.com/Thota-Yatin-123/dice-counter.git
cd dice-counter
python3 DiceCounter.py
```

Enter a positive integer when prompted.

## Concepts Practised

- Random number generation with `random.randint()`
- Lists and `append()`
- `for` loops and `list.count()`
- Percentage calculations and formatted output

## Current Limitations

- The program expects a positive integer. Non-numeric input raises an error.
- A roll count of zero is not handled and causes a division-by-zero error.
- Results are simulated; they are not physical dice rolls.

## Author

**Yatin Thota**
