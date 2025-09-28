import importlib.util
import sys
import os
from game.base_morty import BaseMorty


class MortyLoader:
    """Loads Morty implementations dynamically"""
    
    @staticmethod
    def load_morty(file_path: str, class_name: str) -> BaseMorty:
        """
        Load a Morty implementation from a file
        
        Args:
            file_path: Path to the Python file containing the Morty class
            class_name: Name of the Morty class to instantiate
        
        Returns:
            Instance of the Morty class
        """
        # Check if file exists
        if not os.path.exists(file_path):
            print(f"Error: Morty implementation file not found: {file_path}")
            print("Please check the file path and try again.")
            print("Example: python randm.py 3 ./morties/classic_morty.py ClassicMorty")
            sys.exit(1)
        
        try:
            # Load the module from file
            spec = importlib.util.spec_from_file_location("morty_module", file_path)
            if spec is None or spec.loader is None:
                raise ImportError(f"Could not load module from {file_path}")
            
            module = importlib.util.module_from_spec(spec)
            sys.modules["morty_module"] = module
            spec.loader.exec_module(module)
            
            # Get the class from the module
            if not hasattr(module, class_name):
                print(f"Error: Class '{class_name}' not found in {file_path}")
                print(f"Available classes: {[name for name in dir(module) if not name.startswith('_')]}")
                print("Example: python randm.py 3 ./morties/classic_morty.py ClassicMorty")
                sys.exit(1)
            
            morty_class = getattr(module, class_name)
            
            # Instantiate and verify it's a proper Morty
            morty_instance = morty_class()
            
            if not isinstance(morty_instance, BaseMorty):
                print(f"Error: {class_name} does not inherit from BaseMorty")
                print("All Morty implementations must extend the BaseMorty class.")
                sys.exit(1)
            
            return morty_instance
            
        except Exception as e:
            print(f"Error loading Morty implementation: {e}")
            print("Please check that the file and class name are correct.")
            print("Example: python randm.py 3 ./morties/classic_morty.py ClassicMorty")
            sys.exit(1)