# 🎮 Hangman Game

A professional command-line implementation of the classic **Hangman** game developed in **Python**. The application demonstrates core Python programming concepts such as functions, loops, conditional statements, lists, string manipulation, and input validation while providing an interactive gaming experience.

## 📖 Overview

Hangman is a word-guessing game where the player attempts to identify a hidden word by guessing one letter at a time. Each incorrect guess brings the player closer to losing the game by progressively completing the hangman figure.

This project is designed as a beginner-friendly Python application and serves as an excellent demonstration of fundamental programming principles.

---

## ✨ Features

- Random word selection from a predefined word list
- Interactive command-line interface
- ASCII art representation of the hangman
- Input validation for user entries
- Duplicate guess detection
- Remaining attempts counter
- Win and loss detection
- Replay option without restarting the program
- Clean, modular, and well-documented code

---

## 🛠️ Built With

- **Python 3.x**
- **Random Module (Built-in Library)**

No external libraries or dependencies are required.

---

## 📂 Project Structure

```
Hangman-Game/
│
├── hangman.py          # Main source code
└── README.md           # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

Ensure Python 3.x is installed on your system.

Check your Python version:

```bash
python --version
```

or

```bash
python3 --version
```

---

## ▶️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/Hangman-Game.git
```

### Navigate into the project directory

```bash
cd Hangman-Game
```

### Run the application

```bash
python hangman.py
```

---

## 🎯 Gameplay

1. The program randomly selects a word.
2. The player guesses one letter at a time.
3. Correct guesses reveal the matching letters.
4. Incorrect guesses increase the hangman drawing.
5. The player has a maximum of **6 incorrect guesses**.
6. The game ends when:
   - The player successfully guesses the word.
   - The maximum number of incorrect guesses is reached.

---

## 🖥️ Sample Output

```
========================================
WELCOME TO HANGMAN
========================================

The word has 8 letters.

Word: _ _ _ _ _ _ _ _

Guessed Letters: None

Incorrect Guesses Remaining: 6

Guess a letter:
```

---

## 💡 Core Python Concepts Demonstrated

- Functions
- Lists
- Loops
- Conditional Statements
- String Operations
- User Input Handling
- Input Validation
- Random Module
- Program Control Flow

---

## 📈 Future Enhancements

Potential improvements include:

- Difficulty levels (Easy, Medium, Hard)
- Categories (Animals, Movies, Technology, Sports)
- Scoreboard and High Score System
- Hint Feature
- Word Database from External File
- Colored Terminal Output
- Multiplayer Mode
- Graphical User Interface (Tkinter)
- Sound Effects
- Online Leaderboard

---

## 🧪 Testing

The application has been designed to handle:

- Invalid inputs
- Duplicate letter guesses
- Uppercase and lowercase inputs
- Game restart functionality
- Win/Loss conditions

---

## 🤝 Contributing

Contributions are welcome.

To contribute:

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push to your branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

## 📄 License

This project is licensed under the **MIT License**.

Feel free to use, modify, and distribute this project for educational and personal purposes.

---

## 👨‍💻 Author

**Rushith Chidimilla**

Python Developer | Computer Science Student

GitHub: https://github.com/your-username

---

## ⭐ Support

If you found this project helpful, consider giving it a **⭐ Star** on GitHub. It helps others discover the project and motivates future improvements.

---

### Thank you for visiting this project!
```