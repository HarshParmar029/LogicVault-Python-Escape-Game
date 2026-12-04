<div align="center">

# 🔐 LogicVault

### A Text-Based Escape Room Challenge System in Python

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Type](https://img.shields.io/badge/Type-CLI%20Game-success)
![Modules](https://img.shields.io/badge/Modules-random%20%7C%20time%20%7C%20datetime-blue)
![Tests](https://img.shields.io/badge/Tests-unittest%20passing-brightgreen)
![Dependencies](https://img.shields.io/badge/Dependencies-None-lightgrey)

**ICT | 3rd Semester | Programming with Python (PWP) | Take Home Project 5**

👤 **Harsh Parmar** &nbsp;|&nbsp; 🆔 **92500133012**

</div>

---

## 📖 About the Project

You are **locked inside LogicVault**. Four rooms stand between you and the exit, and each door opens only when you solve its puzzle. The game **times your escape**, adds a **10-second penalty** for every wrong or invalid answer, and saves your score on a **Top-5 leaderboard**.

Every game is different because all puzzle values are generated **randomly**.

## ✨ Features

- 🎮 Menu-driven: **Start game / View leaderboard / Exit**
- 🎲 Random puzzles every game (no two runs are the same)
- ⏱️ Stopwatch + **+10 s penalty** for wrong/invalid answers
- 🏆 Leaderboard with **5 fastest players and dates**
- 🚪 Type `quit` **at any time**: game stops, no score saved
- 🛡️ Crash-proof: invalid input, missing/corrupt files, Ctrl+C / Ctrl+D all handled
- 🧩 Clean modular code with docstrings
- ✅ Unit tests included

## 🚪 The Rooms

| # | Room | Challenge | Concepts Used |
|---|------|-----------|---------------|
| 1 | **Prime Door** | Enter the next prime after a random number | Loops, conditions |
| 2 | **Fibonacci Lock** | Enter the next number of a Fibonacci sequence | Recursion, modules |
| 3 | **Triangle Gate** | Pick the right-angled triangle (exactly **one** is correct) | Tuples, lists, conditions |
| 4 | **Secret File** | Find the word appearing **exactly 3 times** in a line read from `clues.txt` | File handling, strings, dictionaries |

## 🖼️ Screenshots

| Room 1 – Prime Door | Room 2 – Fibonacci Lock |
|:---:|:---:|
| ![Room 1](screenshots/room1.png) | ![Room 2](screenshots/room2.png) |

| Room 3 – Triangle Gate | Room 4 – Secret File |
|:---:|:---:|
| ![Room 3](screenshots/room3.png) | ![Room 4](screenshots/room4.png) |

| Escaped! | Leaderboard |
|:---:|:---:|
| ![Escaped](screenshots/escaped.png) | ![Leaderboard](screenshots/leaderboard.png) |

## 💻 Sample Run

```text
===== LOGICVAULT =====
1. Start game
2. View leaderboard
3. Exit
>> 1
Enter your name:
>> Asha

ROOM 1: Enter the next prime number after 23.
>> 27
Wrong. 10-second penalty.
>> 29
Door opened!

ROOM 2: 1, 1, 2, 3, 5, 8, ?
>> 13
Door opened!

ROOM 3: Which is a right-angled triangle?
A. (2, 3, 4)  B. (6, 8, 10)  C. (5, 5, 5)
>> B
Door opened!

ROOM 4: The file contains: key door key lamp door key
Which word appears exactly three times?
>> key
Door opened!

You escaped!
Time: 95 s  Penalty: 10 s  Escape time: 105 s
```

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/HarshParmar029/LogicVault-Python-Escape-Game.git
cd LogicVault-Python-Escape-Game

# 2. Run the game (no installation needed)
python main.py

# 3. (Optional) Run the tests
python test_logicvault.py
```

> Requires **Python 3.8+**. Uses only the standard library.

## 🌐 Web Edition (localhost)

A stylish browser version of the same game, using the same `rooms.py`, `player.py` and `leaderboard.py`.

```bash
python web.py
```
Then open **http://localhost:8000** (it opens automatically). Features: live timer, penalty counter, room progress bar, animated vault door, confetti on escape and a medal leaderboard. No extra libraries needed.

## 📁 Project Structure

```text
LogicVault-Python-Escape-Game/
├── main.py              # Menu, game flow, timer
├── rooms.py             # User-defined module: 4 room functions + puzzle generators
├── web.py               # Web edition (localhost:8000)
├── static/index.html    # Web UI
├── player.py            # Player class (name, penalties, escape time)
├── leaderboard.py       # Save/load scores, Top-5 display
├── clues.txt            # Clue lines for Room 4
├── leaderboard.txt      # Saved scores (name|time|date)
├── test_logicvault.py   # Unit tests
├── screenshots/         # Room + leaderboard screenshots
└── README.md
```

## 🔄 Game Flow

```mermaid
flowchart TD
    A[Menu] -->|1| B[Enter name + start timer]
    A -->|2| L[Show Top 5 leaderboard]
    A -->|3| X[Exit]
    B --> R1[Room 1: Prime Door]
    R1 -->|correct| R2[Room 2: Fibonacci Lock]
    R2 -->|correct| R3[Room 3: Triangle Gate]
    R3 -->|correct| R4[Room 4: Secret File]
    R4 -->|correct| E[Escaped! Escape time = time + penalties]
    E --> S[Save score to leaderboard.txt]
    S --> A
    R1 -.wrong / invalid: +10 s.-> R1
    R1 -.quit.-> Q[No score saved] --> A
```

## 📋 Requirements Checklist

| Requirement | Where |
|---|---|
| Menu (Start / Leaderboard / Exit) | `main.py` |
| `Player` class with name, penalties, escape time | `player.py` |
| User-defined module with room functions | `rooms.py` |
| `random`, `time`, `datetime` modules | `rooms.py`, `player.py`, `leaderboard.py` |
| File handling (clue file + leaderboard) | `rooms.py`, `leaderboard.py` |
| Exception handling (wrong input, missing files) | all files |
| 10 s penalty per wrong/invalid answer | `rooms.py` → `play_room()` |
| `quit` anytime, no score saved | `rooms.py` → `QuitGame` |
| Exactly one right-angled option | `rooms.py` → `generate_room3()` |
| Exactly one word appears 3 times | `rooms.py` → `three_time_word()` |
| Top 5 fastest with dates | `leaderboard.py` |

## 🧠 Key Design Ideas

- **Separation of concerns:** puzzle generation (`generate_roomN`) is separate from user interaction (`roomN_*`), which makes testing easy.
- **One shared input loop:** `play_room()` handles correct, wrong, invalid and `quit` for all rooms, so there is no repeated code.
- **Custom exception** `QuitGame` stops the game cleanly from anywhere without saving a score.
- **Self-healing files:** if `clues.txt` is missing, it is recreated automatically; corrupted leaderboard lines are skipped.

## 👨‍💻 Author

**Harsh Parmar**
ICT, 3rd Semester | Enrollment No: **92500133012**
GitHub: [@HarshParmar029](https://github.com/HarshParmar029)
Video Link: https://drive.google.com/file/d/1wEvjdXBq0dzb9tCL-hLSXaQRVMeyJd6P/view?usp=sharing

---

<div align="center">⭐ If you liked this project, give it a star! ⭐</div>
