from prettytable import PrettyTable
from typing import Tuple


class GameStatistics:
    """Tracks game statistics"""
    
    def __init__(self):
        self.rounds_switched = 0
        self.rounds_stayed = 0
        self.wins_switched = 0
        self.wins_stayed = 0
    
    def record_game(self, rick_won: bool, rick_switched: bool):
        """Record a game result"""
        if rick_switched:
            self.rounds_switched += 1
            if rick_won:
                self.wins_switched += 1
        else:
            self.rounds_stayed += 1
            if rick_won:
                self.wins_stayed += 1
    
    def print_statistics(self, theoretical_probs: Tuple[float, float]):
        """Print the game statistics table"""
        table = PrettyTable()
        table.field_names = ["Game results", "Rick switched", "Rick stayed"]
        
        table.add_row(["Rounds", self.rounds_switched, self.rounds_stayed])
        table.add_row(["Wins", self.wins_switched, self.wins_stayed])
        
        # Calculate experimental probabilities
        p_switch = (self.wins_switched / self.rounds_switched * 1.0) if self.rounds_switched > 0 else None
        p_stay = (self.wins_stayed / self.rounds_stayed * 1.0) if self.rounds_stayed > 0 else None
        
        p_switch_str = f"{p_switch:.3f}" if p_switch is not None else "?"
        p_stay_str = f"{p_stay:.3f}" if p_stay is not None else "?"
        
        table.add_row(["P (estimate)", p_switch_str, p_stay_str])
        table.add_row(["P (exact)", f"{theoretical_probs[0]:.3f}", f"{theoretical_probs[1]:.3f}"])
        
        print("\n                  GAME STATS")
        print(table)