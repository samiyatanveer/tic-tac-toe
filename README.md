**🎮 Tic-Tac-Toe - Python**
A two-player Tic-Tac-Toe game that runs entirely in the terminal. No libraries, no dependencies, just pure Python logic.

**🖥️ Gameplay Preview**
```
 X | O | X 
---+---+---
   | X |   
---+---+---
 O |   |   
```
Player O, choose position (0-8):

**✨ Features**
```
🎯 Two-player turn-based gameplay in the terminal
🏆 Win detection across all rows, columns, and diagonals
🤝 Draw detection after 9 turns
❌ Input validation, handles invalid numbers and taken spots
```
**Tech Stack**
```
Python 3
No external libraries used
```

**▶️ How to Run**
```
Requirements: Python 3.x
bash# Clone the repository
git clone https://github.com/samiyatanveer/tic-tac-toe-cli.git

# Navigate into the folder
cd tic-tac-toe

# Run the game
python tic_tac_toe.py
```

**🗺️ Board Position Reference**
```
 0 | 1 | 2 
---+---+---
 3 | 4 | 5 
---+---+---
 6 | 7 | 8
Players enter a number (0–8) to place their symbol on that position.
```

**🧠 How It Works**

The board is a list of 9 positions, initialized as empty spaces
Players alternate turns entering a position number
After each move, all 8 winning combinations are checked
If all 9 positions are filled with no winner, a draw is declared
Input validation ensures only valid, unoccupied positions are accepted


**📁 Project Structure**
```
tic-tac-toe-cli/
│
└── tic_tac_toe.py    # Main game file
└── README.md         # Project documentation
```
**👩‍💻 Author**
Samiya Tanveer
B.S. Business & IT — University of Punjab
