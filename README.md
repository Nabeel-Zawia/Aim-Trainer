# Aim-Trainer
A fast-paced aim training game built with Python and Pygame. Test your reflexes, precision, and consistency across multiple difficulty levels from relaxed practice to absolute chaos.

---

# Overview

This project is a desktop aim trainer designed to improve mouse accuracy and reaction time. Targets appear on the screen, grow, and shrink click them before they disappear or you lose lives.
Each difficulty mode changes how fast targets spawn, how big they grow, and how many mistakes you can afford.

---

# Installation

1- Make sure you have Python installed recommended 3.10 or 3.11 
2- Install dependencies:
```py
pip install pygame
```
3- Run the game
```py
python app.py
```

---

# Gameplay Mechanics

- Targets grow and shrink over time
- If a target disappears → counts as a miss
- Missing too many targets → Game Over
- Clicking targets → increases hits
- Accuracy is calculated as:
```
accuracy = (hits / clicks) * 100
```
- Speed is calculated as:
```
speed = hits / elapsed_time
```

---
