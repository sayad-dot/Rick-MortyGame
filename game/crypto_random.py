import secrets
import hmac
import hashlib


class CryptoRandom:
    """Handles provably fair cryptographic random generation"""
    
    def __init__(self):
        self.generations = []
    
    def generate_fair_random(self, max_value: int, user_prompt: str, hmac_label: str) -> int:
        """
        Generate a fair random number using collaborative cryptographic protocol
        
        Args:
            max_value: Maximum value (exclusive) for the random number
            user_prompt: Prompt to show the user for their input
            hmac_label: Label for the HMAC display
        
        Returns:
            The fair random number
        """
        # Generate secret key (256 bits = 32 bytes)
        key = secrets.token_bytes(32)
        
        # Generate Morty's random value
        morty_value = secrets.randbelow(max_value)
        
        # Calculate HMAC using SHA-3
        h = hmac.new(key, 
                     str(morty_value).encode(), 
                     hashlib.sha3_256)
        hmac_value = h.hexdigest().upper()
        
        # Display HMAC to Rick
        print(f"Morty: {hmac_label}={hmac_value}")
        
        # Get Rick's value
        while True:
            try:
                print(f"Morty: {user_prompt}")
                rick_value = int(input("Rick: "))
                if 0 <= rick_value < max_value:
                    break
                print(f"Morty: Jeez Rick, the number should be between 0 and {max_value-1}!")
            except ValueError:
                print("Morty: Come on Rick, I need a number!")
        
        # Calculate final result
        result = (morty_value + rick_value) % max_value
        
        # Store this generation for later reveal
        generation = {
            'key': key,
            'morty_value': morty_value,
            'rick_value': rick_value,
            'result': result,
            'max_value': max_value
        }
        self.generations.append(generation)
        
        return result
    
    def reveal_generation(self, index: int, label: str):
        """Reveal the values from a specific generation for verification"""
        if index >= len(self.generations):
            return
        
        gen = self.generations[index]
        print(f"Morty: Aww man, my {label} random value is {gen['morty_value']}.")
        print(f"Morty: KEY{index+1}={gen['key'].hex().upper()}")
        print(f"Morty: So the {label} fair number is ({gen['morty_value']} + {gen['rick_value']}) % {gen['max_value']} = {gen['result']}.")