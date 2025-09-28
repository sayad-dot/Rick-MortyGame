from abc import ABC, abstractmethod
from typing import Optional, Tuple


class BaseMorty(ABC):
    """Abstract base class for all Morty implementations"""
    
    def __init__(self):
        self.crypto_random = None  # Will be set by the game
    
    def set_crypto_random(self, crypto_random):
        """Set the cryptographic random generator"""
        self.crypto_random = crypto_random
    
    @abstractmethod
    def should_remove_boxes(self, n_boxes: int, rick_choice: int, gun_location: int) -> bool:
        """Decide whether to remove N-2 boxes"""
        pass
    
    @abstractmethod
    def select_box_to_keep(self, n_boxes: int, rick_choice: int, gun_location: int) -> Optional[int]:
        """Select which box to keep (besides Rick's choice). Return None if not removing boxes."""
        pass
    
    @abstractmethod
    def calculate_probability(self, n_boxes: int) -> Tuple[float, float]:
        """Calculate theoretical probabilities for (switching, staying)"""
        pass
    
    @abstractmethod
    def get_remarks(self, event: str) -> str:
        """Get Morty-specific remarks for different game events"""
        pass