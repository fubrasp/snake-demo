import random
from typing import Tuple, List
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import GRID_WIDTH, GRID_HEIGHT, FOOD_POINTS


class Food:
    """Modèle de la nourriture: position et valeur en points."""

    def __init__(self):
        self.position: Tuple[int, int] = (0, 0)
        self.points = FOOD_POINTS

    def spawn(self, snake_body: List[Tuple[int, int]]):
        """Place la nourriture à une position aléatoire non occupée."""
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                self.position = (x, y)
                break

    def to_dict(self) -> dict:
        """Sérialise la nourriture pour la sauvegarde."""
        return {
            'position': self.position,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Food':
        """Crée une nourriture à partir de données sauvegardées."""
        food = cls()
        food.position = tuple(data['position'])
        return food
