# 🎓 Adaptive Math Learning Prototype

AI-Powered Personalized Difficulty Adjustment System

This project is a **minimal adaptive learning system** designed for children (ages 5–10) to practice basic math skills.
The system dynamically adjusts the difficulty of math puzzles based on **user accuracy** and **response time**, keeping the learner in their optimal challenge zone.

This project fulfills all requirements of the **Adaptive Learning Assignment**.

---

## 🚀 Features

### ✔ Puzzle Generator

* Generates math questions across **Easy, Medium, Hard** difficulty levels
* Supports addition, subtraction, multiplication
* Division questions always produce whole-number answers
* Difficulty determines number ranges and available operations

### ✔ Performance Tracking

* Tracks correctness (correct/incorrect)
* Records response time per question
* Computes:

  * Accuracy (%)
  * Average response time (seconds)

### ✔ Adaptive Intelligence (Rule-Based AI)

Difficulty automatically changes based on performance:

* **Increase difficulty** if

  * accuracy ≥ 80%
  * AND avg response time < 5 seconds

* **Decrease difficulty** if

  * accuracy ≤ 40%

* **Otherwise** keep current difficulty

### ✔ End-of-Session Summary

Displays:

* Total questions
* Correct answers
* Incorrect answers
* Accuracy
* Average response time
* Recommended next difficulty

---

## 🧠 System Architecture

```
User Input → Puzzle Generator → Timer Start
           ↓                   ↓
    Performance Tracker ← Timer End
           ↓
     Adaptive Engine
           ↓
Next Difficulty Level
```

---

## 📁 Project Structure

```
math-adaptive-prototype/
├── README.md
├── requirements.txt
└── src/
    ├── main.py
    ├── puzzle_generator.py
    ├── tracker.py
    └── adaptive_engine.py
```

---

## ▶️ Running the Project

### 1. Install Python (3.9+)

### 2. Run the program:

```bash
python src/main.py
```

### 3. Follow the instructions:

* Enter your name
* Choose a difficulty
* Solve math questions
* Watch difficulty adapt automatically
* Receive a performance summary

---

## 📊 Example Output

```
Question 1: 8 + 3 = ?
Correct! Time taken: 2.1s
Updated difficulty → MEDIUM

Question 2: 14 * 2 = ?
Incorrect. Correct answer was 28.
Updated difficulty → EASY

--- SESSION SUMMARY ---
total_questions: 5
correct_answers: 3
incorrect_answers: 2
accuracy: 60.0
average_time: 3.14

Recommended next level: MEDIUM
```

---

## 🧩 Why Rule-Based AI Was Chosen

Rule-based adaptive logic was selected because:

* It is simple, explainable, reliable
* Works well for small data
* No training data is needed
* Perfect for showing core adaptive concepts
* ML-based adaptation can be added as future enhancement

---

## 📈 Future Improvements (Optional Enhancements)

* Integrate logistic regression or decision tree to predict difficulty
* Add streak-based difficulty adaptation
* Store historical performance for long-term skill modeling
* Add a child-friendly GUI (Tkinter/Streamlit)
* Add sound, animations, rewards

---

## 👩‍💻 Author

Vaishali Shivkumar

