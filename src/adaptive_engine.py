# src/adaptive_engine.py

def get_next_difficulty(current_difficulty: str, accuracy: float, avg_time: float):
    """
    Determines the next difficulty level based on user performance.

    Args:
        current_difficulty (str): "easy", "medium", or "hard"
        accuracy (float): percentage of correct responses (0–100)
        avg_time (float): average response time in seconds

    Returns:
        str: next difficulty level
    """

    current_difficulty = current_difficulty.lower()

    # RULE 1: Increase difficulty
    if accuracy >= 80 and avg_time < 5:
        if current_difficulty == "easy":
            return "medium"
        elif current_difficulty == "medium":
            return "hard"
        else:
            return "hard"  # already highest level

    # RULE 2: Decrease difficulty
    if accuracy <= 40:
        if current_difficulty == "hard":
            return "medium"
        elif current_difficulty == "medium":
            return "easy"
        else:
            return "easy"  # already lowest level

    # RULE 3: Keep same difficulty
    return current_difficulty


# # Test the adaptive engine
# if __name__ == "__main__":
#     print(get_next_difficulty("easy", 90, 3))     # expect → medium
#     print(get_next_difficulty("medium", 85, 4))   # expect → hard
#     print(get_next_difficulty("hard", 30, 10))    # expect → medium
#     print(get_next_difficulty("medium", 50, 6))   # expect → medium
