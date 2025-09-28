#!/usr/bin/env python3
"""
Rick and Morty Box Game
A probability game with provably fair cryptographic random generation
"""

from game.args_parser import ArgsParser
from game.morty_loader import MortyLoader
from game.core import GameCore


def main():
    """Main entry point for the game"""
    # Parse command-line arguments
    n_boxes, morty_file, morty_class = ArgsParser.parse_args()
    
    # Load the Morty implementation
    morty = MortyLoader.load_morty(morty_file, morty_class)
    
    # Create and run the game
    game = GameCore(n_boxes, morty)
    game.run()


if __name__ == "__main__":
    main()