# Number Guessing Game (Python CLI)

A command-line number guessing game where the player tries to guess a randomly generated number within a user-defined range. The game includes attempt limits, feedback system, and best score tracking.

## Features

- User-defined number range (dynamic difficulty)
- Random number generation within range
- Limited attempts per round (5 tries)
- Hints system:
  - Too high / Too low feedback
- Best score tracking (minimum attempts record)
- Replay system (continuous gameplay loop)
- Input validation with error handling

## Tech Stack

- Python 3
- Random module

## Project Structure

```bash
├── main.py
└── README.md
```

## How It Works

1. User enters minimum and maximum range
2. System generates a random number in that range
3. Player guesses the number
4. After each guess:
   - System gives feedback (too high / too low)
   - Attempts decrease
5. Player wins by guessing correctly within 5 tries
6. Game tracks best score across sessions

## Example Gameplay

```
Enter the minimum number: 1
Enter the maximum number: 10

Guess the number between 1 and 10: 5
Too high! Try again. Attempts left: 4

Guess the number between 1 and 10: 3
Too low! Try again. Attempts left: 3

Guess the number between 1 and 10: 4
Congratulations! You guessed the number in 3 attempts.
Best Score: 3
```

## Key Functions

### `specify_range()`
Takes user input for range and generates a random target number.

### `guess_num(min, max)`
Handles validated user guesses within range.

### `guessing_game(guess)`
Core game logic including attempt tracking and win/loss conditions.

## Concepts Demonstrated

- Random number generation
- Input validation
- Loop control systems
- Exception handling (try/except)
- Game state tracking
- Best score persistence (session-based)
- CLI game architecture

## Future Improvements

- Add difficulty levels (easy / medium / hard)
- Store best score permanently using files or database
- Add timer-based challenge mode
- Add hint system (e.g., closer/farther feedback)
- Convert into GUI or web-based game
- Add leaderboard system
- AI-generated adaptive difficulty

## Learning Outcome

This project demonstrates core problem-solving logic, user interaction handling, and game loop design in Python.

## Author

Built by Salwa
