import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.base_morty import BaseMorty
from typing import Optional, Tuple


class LazyMorty(BaseMorty):
    """
    Lazy Morty implementation:
    - Always removes N-2 boxes when Rick's initial guess is wrong
    - Never removes the box with the portal gun
    - Always keeps the lowest indexed box (besides Rick's choice)
    - Doesn't use random selection at all
    """
    
    def should_remove_boxes(self, n_boxes: int, rick_choice: int, gun_location: int) -> bool:
        """Always removes boxes (but lazily)"""
        return True
    
    def select_box_to_keep(self, n_boxes: int, rick_choice: int, gun_location: int) -> Optional[int]:
        """
        Select which box to keep besides Rick's choice.
        LazyMorty always keeps the box with the gun if Rick guessed wrong,
        or the lowest indexed box if Rick guessed right.
        """
        if rick_choice == gun_location:
            # Rick guessed correctly - keep the lowest indexed box that's not Rick's
            for i in range(n_boxes):
                if i != rick_choice:
                    return i
        else:
            # Rick guessed wrong - keep the box with the gun
            return gun_location
    
    def calculate_probability(self, n_boxes: int) -> Tuple[float, float]:
        """
        Calculate theoretical probabilities for Lazy Morty
        Same as Classic Morty since behavior is deterministic but equivalent
        Switching wins (N-1)/N of the time
        Staying wins 1/N of the time
        """
        p_switch = (n_boxes - 1) / n_boxes
        p_stay = 1 / n_boxes
        return (p_switch, p_stay)
    
    def get_remarks(self, event: str) -> str:
        """Get Lazy Morty remarks"""
        remarks = {
            "round_end": "Ugh, can we just... can we just finish this, Rick?",
            "boxes_removed": "I'm just gonna remove these boxes, okay? Don't make it complicated.",
            "game_start": "*yawn* Do we really have to do this again?"
        }
        return remarks.get(event, "")