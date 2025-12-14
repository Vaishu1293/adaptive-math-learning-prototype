# src/puzzle_generator.py

import random

def generate_puzzle(difficulty: str):
    """
    Generates a math puzzle based on difficulty level.
    Returns:
        question (str): The math expression shown to the user
        answer (int): The correct answer
    """

    difficulty = difficulty.lower()

    # EASY LEVEL
    if difficulty == "easy":
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        operator = random.choice(["+", "-"])

    # MEDIUM LEVEL
    elif difficulty == "medium":
        num1 = random.randint(1, 20)
        num2 = random.randint(1, 20)
        operator = random.choice(["+", "-", "*"])

    # HARD LEVEL
    elif difficulty == "hard":
        operator = random.choice(["+", "-", "*", "/"])

        # Special handling for clean division
        if operator == "/":
            num2 = random.randint(1, 10)        # divisor
            answer = random.randint(1, 10)      # quotient
            num1 = num2 * answer               # ensures no decimals
            question = f"{num1} / {num2}"
            return question, answer

        # For +, -, *, use larger range
        num1 = random.randint(1, 50)
        num2 = random.randint(1, 50)

    else:
        raise ValueError("Invalid difficulty level. Use Easy, Medium, or Hard.")

    # Compute the answer for non-division cases
    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    elif operator == "*":
        answer = num1 * num2

    # Build the question
    question = f"{num1} {operator} {num2}"
    return question, answer


# if __name__ == "__main__":
#     for level in ["easy", "medium", "hard"]:
#         q, a = generate_puzzle(level)
#         print(level.upper(), "→", q, "=", a)
