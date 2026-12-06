from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "pisay")

    def display_puzzle(self):
        print("\n===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position backward in the alphabet.\n")

    def check_answer(self, user_answer):
        # Check solved or locked
        if self.get_status():
            print("Puzzle already solved.")
            return True

        if self.is_locked_out():
            print("Puzzle locked! Maximum attempts reached.")
            return False

        # Clean input
        cleaned = user_answer.strip().upper()

        # Compare
        if self.is_correct(cleaned):
            print("Correct! You decoded the message.")
            self.mark_solved()
            return True
        else:
            print("Incorrect answer.")
            self.record_attempt()
            return False