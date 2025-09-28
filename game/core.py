from game.crypto_random import CryptoRandom
from game.statistics import GameStatistics
from game.base_morty import BaseMorty


class GameCore:
    """Main game logic"""
    
    def __init__(self, n_boxes: int, morty: BaseMorty):
        self.n_boxes = n_boxes
        self.morty = morty
        self.crypto_random = CryptoRandom()
        self.statistics = GameStatistics()
        
        # Set crypto random for Morty
        self.morty.set_crypto_random(self.crypto_random)
    
    def play_round(self):
        """Play a single round of the game"""
        print(f"\nMorty: Oh geez, Rick, I'm gonna hide your portal gun in one of the {self.n_boxes} boxes, okay?")
        
        # Generate gun location using fair random
        gun_location = self.crypto_random.generate_fair_random(
            self.n_boxes,
            f"Rick, enter your number [0,{self.n_boxes}) so you don't whine later that I cheated, alright?",
            "HMAC1"
        )
        
        # Rick's initial guess
        while True:
            try:
                print(f"Morty: Okay, okay, I hid the gun. What's your guess [0,{self.n_boxes})?")
                rick_choice = int(input("Rick: "))
                if 0 <= rick_choice < self.n_boxes:
                    break
                print(f"Morty: Jeez Rick, pick a box between 0 and {self.n_boxes-1}!")
            except ValueError:
                print("Morty: Come on Rick, I need a number!")
        
        # Morty decides whether to remove boxes
        final_choice = rick_choice
        rick_switched = False
        box_to_keep = None
        
        if self.morty.should_remove_boxes(self.n_boxes, rick_choice, gun_location):
            # Get the box to keep (besides Rick's choice)
            box_to_keep = self.morty.select_box_to_keep(self.n_boxes, rick_choice, gun_location)
            
            if box_to_keep is not None:
                # Generate fair random for box selection 
                print("Morty: Let's, uh, generate another value now, I mean, to select a box to keep in the game.")
                fair_box_index = self.crypto_random.generate_fair_random(
                    self.n_boxes - 1,  # N-1 options (excluding Rick's choice)
                    f"Rick, enter your number [0,{self.n_boxes-1}), and, uh, don't say I didn't play fair, okay?",
                    "HMAC2"
                )
                
                # For ClassicMorty, use the fair random if Rick guessed correctly
                if isinstance(self.morty.__class__.__name__, str) and "Classic" in self.morty.__class__.__name__:
                    if rick_choice == gun_location:
                        # Map fair random to actual box index (excluding Rick's choice)
                        available_boxes = [i for i in range(self.n_boxes) if i != rick_choice]
                        box_to_keep = available_boxes[fair_box_index]
                
                print(f"Morty: I'm keeping the box you chose, I mean {rick_choice}, and the box {box_to_keep}.")
                print(f"Morty: You can switch your box (enter {box_to_keep}), or, you know, stick with it (enter {rick_choice}).")
                
                while True:
                    try:
                        choice = int(input("Rick: "))
                        if choice == rick_choice:
                            rick_switched = False
                            break
                        elif choice == box_to_keep:
                            rick_switched = True
                            final_choice = box_to_keep
                            break
                        else:
                            print(f"Morty: Rick, you can only choose {rick_choice} or {box_to_keep}!")
                    except ValueError:
                        print("Morty: Come on Rick, pick one of the boxes!")
        
        # Reveal the generations in the correct order
        self.crypto_random.reveal_generation(0, "1st")
        if len(self.crypto_random.generations) > 1:
            self.crypto_random.reveal_generation(1, "2nd")
        
        # Check if Rick won
        rick_won = (final_choice == gun_location)
        
        print(f"Morty: Your portal gun is in the box {gun_location}.")
        
        if rick_won:
            print("Morty: Aw jeez, you found it, Rick! I guess we're going on another one of *your* adventures...")
        else:
            print("Morty: Aww man, you lost, Rick. Now we gotta go on one of *my* adventures!")
        
        # Add Morty-specific remarks
        remarks = self.morty.get_remarks("round_end")
        if remarks:
            print(f"Morty: {remarks}")
        
        # Record statistics
        self.statistics.record_game(rick_won, rick_switched)
        
        # Reset crypto random for next round
        self.crypto_random = CryptoRandom()
        self.morty.set_crypto_random(self.crypto_random)
    
    def run(self):
        """Run the main game loop"""
        print(f"Starting game with {self.n_boxes} boxes and {self.morty.__class__.__name__}")
        
        while True:
            self.play_round()
            
            print("\nMorty: D-do you wanna play another round (y/n)?")
            response = input("Rick: ").strip().lower()
            
            if response != 'y':
                break
        
        print("Morty: Okay... uh, bye!")
        
        # Print statistics
        theoretical_probs = self.morty.calculate_probability(self.n_boxes)
        self.statistics.print_statistics(theoretical_probs)