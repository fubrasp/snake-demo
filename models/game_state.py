from enum import Enum
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import LEVELS


class GameStatus(Enum):
    """États possibles du jeu."""
    PLAYING = "playing"
    PAUSED = "paused"
    GAMEOVER = "gameover"


class GameState:
    """État du jeu: score, niveau, vitesse et statut."""

    def __init__(self):
        self.score = 0
        self.level = 1
        self.status = GameStatus.PLAYING

    @property
    def fps(self) -> int:
        """Retourne la vitesse (FPS) du niveau actuel."""
        return LEVELS[self.level]['fps']

    def add_score(self, points: int):
        """Ajoute des points et met à jour le niveau si nécessaire."""
        self.score += points
        self._update_level()

    def _update_level(self):
        """Met à jour le niveau en fonction du score."""
        for level in range(10, 0, -1):
            if self.score >= LEVELS[level]['score_required']:
                self.level = level
                break

    def pause(self):
        """Met le jeu en pause."""
        if self.status == GameStatus.PLAYING:
            self.status = GameStatus.PAUSED

    def resume(self):
        """Reprend le jeu."""
        if self.status == GameStatus.PAUSED:
            self.status = GameStatus.PLAYING

    def game_over(self):
        """Termine la partie."""
        self.status = GameStatus.GAMEOVER

    def reset(self):
        """Réinitialise l'état du jeu."""
        self.score = 0
        self.level = 1
        self.status = GameStatus.PLAYING

    def to_dict(self) -> dict:
        """Sérialise l'état pour la sauvegarde."""
        return {
            'score': self.score,
            'level': self.level,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'GameState':
        """Crée un état à partir de données sauvegardées."""
        state = cls()
        state.score = data['score']
        state.level = data['level']
        state.status = GameStatus.PLAYING
        return state
