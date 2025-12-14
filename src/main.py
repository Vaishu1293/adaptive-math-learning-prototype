# src/main.py

from puzzle_generator import generate_puzzle
from tracker import PerformanceTracker
from adaptive_engine import get_next_difficulty

def main():
    print("Welcome to the Adaptive Math Learning System!")
    name = input("Enter your name: ")

    # Choose starting difficulty
    current_difficulty = input("Choose difficulty (easy, medium, hard): ").lower()
    if current_difficulty not in ["easy", "medium", "hard"]:
        print("Invalid difficulty. Defaulting to EASY.")
        current_difficulty = "easy"

    tracker = PerformanceTracker()

    NUM_QUESTIONS = 5  # you can change this to 10 later

    print(f"\nStarting session for {name} at {current_difficulty.upper()} difficulty...\n")

    for i in range(NUM_QUESTIONS):
        print(f"\nQuestion {i + 1} of {NUM_QUESTIONS}")

        question, correct_answer = generate_puzzle(current_difficulty)

        start_time = tracker.start_timer()
        user_answer = input(f"Solve: {question} = ")
        time_taken = tracker.stop_timer(start_time)

        # Validate and check user's answer
        try:
            user_answer = int(user_answer)
            is_correct = (user_answer == correct_answer)
        except ValueError:
            is_correct = False  # invalid input counts as incorrect

        tracker.record_result(is_correct)

        if is_correct:
            print(f"Correct! Time taken: {round(time_taken, 2)}s")
        else:
            print(f"Incorrect. Correct answer was {correct_answer}. Time: {round(time_taken, 2)}s")

        # Update difficulty after each question
        accuracy = tracker.get_accuracy()
        avg_time = tracker.get_average_time()
        current_difficulty = get_next_difficulty(current_difficulty, accuracy, avg_time)

        print(f"Updated difficulty → {current_difficulty.upper()}")

    # Final summary
    print("\n--- SESSION SUMMARY ---")
    summary = tracker.summary()
    for key, value in summary.items():
        print(f"{key}: {value}")

    print(f"\nRecommended next level: {current_difficulty.upper()}")
    print("Good job! See you next time!")


if __name__ == "__main__":
    main()
