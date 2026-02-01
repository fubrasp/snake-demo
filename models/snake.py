from typing import List, Tuple
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import (
    DIRECTIONS, OPPOSITE_DIRECTIONS, INITIAL_DIRECTION,
    INITIAL_SNAKE_POS, INITIAL_SNAKE_LENGTH, DEFAULT_SNAKE_COLOR,
    GRID_WIDTH, GRID_HEIGHT
)


class Snake:
    """Modèle du serpent: position, direction, corps et couleur."""

    def __init__(self, color: str = DEFAULT_SNAKE_COLOR):
        self.color = color
        self.direction = INITIAL_DIRECTION
        self.body: List[Tuple[int, int]] = []
        self._initialize_body()

    def _initialize_body(self):
        """Initialise le corps du snake au centre de la grille."""
        head_x, head_y = INITIAL_SNAKE_POS
        self.body = []
        for i in range(INITIAL_SNAKE_LENGTH):
            self.body.append((head_x - i, head_y))

    @property
    def head(self) -> Tuple[int, int]:
        """Retourne la position de la tête."""
        return self.body[0]

    def set_direction(self, new_direction: str):
        """Change la direction si ce n'est pas un demi-tour."""
        if new_direction in DIRECTIONS:
            if OPPOSITE_DIRECTIONS.get(new_direction) != self.direction:
                self.direction = new_direction

    def move(self, grow: bool = False):
        """Déplace le snake dans la direction actuelle."""
        dx, dy = DIRECTIONS[self.direction]
        new_head = (self.head[0] + dx, self.head[1] + dy)
        self.body.insert(0, new_head)
        if not grow:
            self.body.pop()

    def check_self_collision(self) -> bool:
        """Vérifie si le snake se mord."""
        return self.head in self.body[1:]

    def check_wall_collision(self) -> bool:
        """Vérifie si le snake touche un mur."""
        x, y = self.head
        return x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT

    def reset(self):
        """Réinitialise le snake."""
        self.direction = INITIAL_DIRECTION
        self._initialize_body()

    def to_dict(self) -> dict:
        """Sérialise le snake pour la sauvegarde."""
        return {
            'body': self.body,
            'direction': self.direction,
            'color': self.color,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Snake':
        """Crée un snake à partir de données sauvegardées."""
        snake = cls(color=data['color'])
        snake.body = [tuple(pos) for pos in data['body']]
        snake.direction = data['direction']
        return snake
