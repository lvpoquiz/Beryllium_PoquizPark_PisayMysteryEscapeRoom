from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

# Create objects
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

# Store in correct order
escape_puzzles = [
    cipher_terminal,
    logic_console,
    final_vault
]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")

    result = puzzle.check_answer(user_answer)

    if result:
        print("✔ Success!")
    else:
        print("✘ Incorrect.")

    attempts = puzzle.get_attempts()
    remaining = 3 - attempts

    print(f"Incorrect Attempts: {attempts}")
    print(f"Remaining Attempts: {remaining}")

    if attempts == 3:
        print("⚠ SECURITY WARNING: Puzzle permanently locked!")

    return result

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None


def solve_current_puzzle():
    current = get_current_puzzle()

    if current is None:
        print("\n🎉 ALL PUZZLES SOLVED! You escaped the laboratory!")
        return

    if current.is_locked_out():
        print("\n⚠ SECURITY ALERT: This puzzle is locked out. You cannot continue.")
        return

    result = run_puzzle(current)

    if result:
        next_puzzle = get_current_puzzle()
        if next_puzzle is None:
            print("\n🎉 ALL PUZZLES SOLVED! You escaped the laboratory!")
        else:
            print(f"\nNext puzzle available: {next_puzzle.puzzle_name}")

def view_progress():
    print("\n===== PUZZLE PROGRESS =====")

    current = get_current_puzzle()

    for puzzle in escape_puzzles:
        name = puzzle.puzzle_name

        if puzzle.get_status():
            status = "SOLVED"
        elif puzzle == current:
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{name} - {status}")

def view_attempts():
    print("\n===== INCORRECT ATTEMPTS =====")

    total = 0
    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(f"{puzzle.puzzle_name}: {attempts}")
        total += attempts

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total}")

