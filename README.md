# 🗺️ Pakistan Divisions Quiz Game (Python)

A geography quiz game built with Python's `turtle` graphics module. A blank map of Pakistan's divisions pops up, and you try to name as many of them as you can from memory!

## What it does

- Shows a blank outline map of Pakistan's divisions
- You type in division names one at a time
- Correct answers get labeled directly on the map in their right spot
- Keeps track of how many you've guessed correctly so far
- Type "Exit" anytime to stop — any divisions you missed get saved to a file so you can study them later

## Files in this project

| File | What it does |
|------|---------------|
| `main.py` | Runs the game — shows the map and checks your answers |
| `pak_divisions.csv` | List of all division names along with their map coordinates |
| `blank_pak_divisions_img.gif` | The blank map image used as the game background |

## How to play

1. A blank map of Pakistan appears along with a text box
2. Type the name of any division you can think of and press Enter
3. If you're correct, the name appears on the map in the right place
4. Keep going until you've named them all, or type "Exit" to stop early
5. Any divisions you missed are saved in a file called `Divisions_to_learn.csv` so you can review them later

## How to run it

1. Make sure you have Python installed on your computer
2. Install the `pandas` library if you don't already have it:

```bash
pip install pandas
```

3. Download or clone this repository
4. Open a terminal in the project folder and run:

```bash
python main.py
```

## Requirements

- Python 3
- `pandas` library
- `turtle` module (comes built-in with Python, no extra installation needed)

## About

This project was built as a fun way to practice reading data from files, working with `pandas`, and combining data with graphics — while also learning the divisions of Pakistan along the way.
