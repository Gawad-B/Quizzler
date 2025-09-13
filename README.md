# Quizzler

A graphical quiz app built with Python and Tkinter.

## Description
This project is a multiple-choice quiz game that fetches questions from the Open Trivia Database API. The app features a graphical interface, score tracking, and instant feedback for each answer.

## How It Works
- Fetches 10 True/False questions from the Open Trivia Database.
- Displays each question in a graphical window.
- Click the **True** or **False** button to answer.
- The app gives instant feedback and tracks your score.
- The game ends when all questions have been answered.

## Requirements
- Python 3.x
- tkinter (standard with Python)
- requests

## Setup
1. Install the required package:
   ```bash
   pip install requests
   ```
2. Ensure the `images/` folder with `true.png` and `false.png` is in the project directory.

## Files
- `main.py`: App entry point and quiz setup.
- `ui.py`: Graphical interface and user interaction.
- `quiz_brain.py`: Quiz logic and score tracking.
- `question_model.py`: Question data structure.
- `data.py`: Fetches questions from the API.
- `images/true.png`, `images/false.png`: Button images.

## Usage
```bash
python main.py
```
- Use the True/False buttons to answer each question.

## License
This project is for educational purposes. 