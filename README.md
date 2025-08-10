# 🐢 Turtle Racing Game

A simple Python game built using the `turtle` graphics module.  
Place your bet on which turtle will win the race, then watch them go!  

---

## 🎮 How It Works
- Six turtles, each with a different color, line up at the starting line.
- You choose a turtle by entering its color.
- The turtles move forward at random speeds until one crosses the finish line.
- The program announces if you won or lost the bet.

---

## 📸 Demo
*(Add a screenshot or GIF if you want)*

---

## 🛠 Requirements
- Python 3.x
- No external libraries are needed (uses the built-in `turtle` and `random` modules).

---

## 📦 Installation & Run

### 1️⃣ Save the code  
Save the game as `main.py`.

### 2️⃣ Run the program  

#### **On Windows (Command Prompt / PowerShell)**
```bash
python main.py
```

If you have multiple Python versions installed, you may need:
```bash
python3 main.py
```

#### **On Mac / Linux (Terminal)**
```bash
python3 main.py
```

---

## 🎯 Game Rules
1. Choose a color from the available turtles:
   - `red`, `orange`, `cyan`, `green`, `blue`, `purple`
2. Once the race starts, each turtle moves forward a random distance between 0–10 units per turn.
3. The first turtle to cross the finish line wins.
4. The game displays whether your bet was correct.

---

## 📜 Code Explanation
- **Turtle Setup**: Creates turtles with different colors and positions them vertically.
- **User Input**: Asks for your bet via a `turtle.textinput()` dialog box.
- **Race Loop**: Runs until a turtle reaches the finish line (`xcor() > 280`).
- **Winner Check**: Compares the winning turtle's color to your bet and prints the result.

---

## 📌 Notes
- The race speed is random every run — no cheating possible 😉
- You can easily add more turtles or change colors by editing the `colors` list and `y_positions`.

---

## 📄 License
This project is for educational purposes and is free to use or modify.
