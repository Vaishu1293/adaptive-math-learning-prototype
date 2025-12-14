# src/tracker.py

import time

class PerformanceTracker:
    def __init__(self):
        self.total_questions = 0
        self.correct_answers = 0
        self.incorrect_answers = 0
        self.response_times = []

    def start_timer(self):
        """Start timing when the question is shown."""
        return time.time()

    def stop_timer(self, start_time):
        """Stop timer and record time taken."""
        end_time = time.time()
        time_taken = end_time - start_time
        self.response_times.append(time_taken)
        return time_taken

    def record_result(self, is_correct: bool):
        """Record whether the user's answer was correct."""
        self.total_questions += 1
        if is_correct:
            self.correct_answers += 1
        else:
            self.incorrect_answers += 1

    def get_accuracy(self):
        """Return accuracy percentage."""
        if self.total_questions == 0:
            return 0
        return (self.correct_answers / self.total_questions) * 100

    def get_average_time(self):
        """Return average response time in seconds."""
        if len(self.response_times) == 0:
            return 0
        return sum(self.response_times) / len(self.response_times)

    def summary(self):
        """Return a summary dictionary for final report."""
        return {
            "total_questions": self.total_questions,
            "correct_answers": self.correct_answers,
            "incorrect_answers": self.incorrect_answers,
            "accuracy": round(self.get_accuracy(), 2),
            "average_time": round(self.get_average_time(), 2),
        }


# # Test this module
# if __name__ == "__main__":
#     tracker = PerformanceTracker()

#     # Simulate answering 3 questions
#     for correct in [True, False, True]:
#         start = tracker.start_timer()
#         time.sleep(1)   # simulate user taking 1 sec to answer
#         tracker.stop_timer(start)
#         tracker.record_result(correct)

#     print(tracker.summary())
