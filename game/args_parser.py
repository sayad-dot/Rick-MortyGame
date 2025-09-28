import sys
from typing import Tuple


class ArgsParser:
    """Parses and validates command-line arguments"""
    
    @staticmethod
    def parse_args() -> Tuple[int, str, str]:
        """
        Parse command-line arguments
        
        Returns:
            Tuple of (n_boxes, morty_file, morty_class)
        """
        if len(sys.argv) != 4:
            print("Error: Incorrect number of arguments.")
            print("Usage: python randm.py <number_of_boxes> <morty_file> <morty_class>")
            print("Example: python randm.py 3 ./morties/classic_morty.py ClassicMorty")
            print("\nArguments:")
            print("  number_of_boxes: Integer greater than 2")
            print("  morty_file: Path to the Morty implementation file")
            print("  morty_class: Name of the Morty class to use")
            sys.exit(1)
        
        # Parse number of boxes
        try:
            n_boxes = int(sys.argv[1])
            if n_boxes <= 2:
                print(f"Error: Number of boxes must be greater than 2 (got {n_boxes}).")
                print("The game requires at least 3 boxes to be meaningful.")
                print("Example: python randm.py 3 ./morties/classic_morty.py ClassicMorty")
                sys.exit(1)
        except ValueError:
            print(f"Error: First argument must be an integer (got '{sys.argv[1]}').")
            print("Example: python randm.py 3 ./morties/classic_morty.py ClassicMorty")
            sys.exit(1)
        
        morty_file = sys.argv[2]
        morty_class = sys.argv[3]
        
        return n_boxes, morty_file, morty_class