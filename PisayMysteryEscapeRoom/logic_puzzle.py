from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Logic Console", "15")

    def display_puzzle(self):
        print("\n===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?\n")

    def check_answer(self, user_answer):
        # Check solved or locked
        if self.get_status():
            print("Puzzle already solved.")
            return True

        if self.is_locked_out():
            print("Puzzle locked! Maximum attempts reached.")
            return False

        cleaned = user_answer.strip()

        # Validate numeric input
        try:
            number = int(cleaned)
        except ValueError:
            print("Invalid input. Please enter a number.")
            self.record_attempt()
            return False

        # Compare
        if self.is_correct(str(number)):
            print("Correct! You solved the logic puzzle.")
            self.mark_solved()
            return True
        else:
            print("Incorrect answer.")
            self.record_attempt()
            return False