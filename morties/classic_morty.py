import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game.base_morty import BaseMorty
from typing import Optional, Tuple


class ClassicMorty(BaseMorty):
    """
    Classic Morty implementation:
    - Always removes N-2 boxes
    - Never removes the box with the portal gun
    - Uses fair random to select which box to keep when Rick guessed correctly
    - If Rick guessed wrong, always keeps the box with the gun
    """
    
    def should_remove_boxes(self, n_boxes: int, rick_choice: int, gun_location: int) -> bool:
        """Always removes boxes"""
        return True
    
    def select_box_to_keep(self, n_boxes: int, rick_choice: int, gun_location: int) -> Optional[int]:
        """
        Select which box to keep besides Rick's choice.
        If Rick guessed wrong, keep the box with the gun.
        If Rick guessed right, this will be overridden by the fair random selection in GameCore.
        """
        if rick_choice != gun_location:
            # Rick guessed wrong - keep the box with the gun
            return gun_location
        else:
            # Rick guessed right - this will be determined by fair random in GameCore
            # Return any valid box for now (will be overridden)
            for i in range(n_boxes):
                if i != rick_choice:
                    return i
    
    def calculate_probability(self, n_boxes: int) -> Tuple[float, float]:
        """
        Calculate theoretical probabilities for Classic Monty Hall
        Switching wins (N-1)/N of the time
        Staying wins 1/N of the time
        """
        p_switch = (n_boxes - 1) / n_boxes
        p_stay = 1 / n_boxes
        return (p_switch, p_stay)
    
    def get_remarks(self, event: str) -> str:
        """Get Classic Morty remarks"""
        remarks = {
            "round_end": "",  # No extra remarks for classic
            "boxes_removed": "",
            "game_start": ""
        }
        return remarks.get(event, "")