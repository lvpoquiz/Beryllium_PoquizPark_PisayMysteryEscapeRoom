from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    def __init__(self, puzzle_name, answer):
        
        self.puzzle_name = puzzle_name

      
        self.__answer = str(answer)   
        self.__solved = False               
        self.__attempts = 0                  


    def get_status(self):
        """Return True if solved, otherwise False."""
        return self.__solved

    def get_attempts(self):
        """Return number of incorrect attempts."""
        return self.__attempts

  
    def is_correct(self, user_answer):
        """Check if submitted answer matches the correct answer."""
        return str(user_answer).strip().lower() == self.__answer.lower()

    def mark_solved(self):
        """Mark puzzle as solved."""
        self.__solved = True

    def record_attempt(self):
        """Increase incorrect attempt counter without exceeding three."""
        if self.__attempts < 3:
            self.__attempts += 1

    def is_locked_out(self):
        """Return True if puzzle is unsolved and has reached 3 incorrect attempts."""
        return not self.__solved and self.__attempts >= 3

  
    @abstractmethod
    def display_puzzle(self):
        """Show puzzle content."""
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        """Process and evaluate user answer."""
        pass

