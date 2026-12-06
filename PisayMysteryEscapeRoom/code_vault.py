from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("\n===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.\n")

    def check_answer(self, user_answer):
        if self.get_status():
            print("Puzzle already solved.")
            return True

        if self.is_locked_out():
            print("Puzzle locked! Maximum attempts reached.")
            return False

        cleaned = user_answer.strip()

        # Must be exactly 4 characters
        if len(cleaned) != 4:
            print("Invalid code format. Must be exactly four digits.")
            self.record_attempt()
            return False

        # Must be digits only
        if not cleaned.isdigit():
            print("Invalid code. Only digits are allowed.")
            self.record_attempt()
            return False

        # Compare
        if self.is_correct(cleaned):
            print("Correct! The vault is unlocked!")
            self.mark_solved()
            return True
        else:
            print("Incorrect vault code.")
            self.record_attempt()
            return False