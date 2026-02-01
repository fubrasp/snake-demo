"""
Snake Game - Point d'entrée principal
Un jeu Snake avec 10 niveaux, sauvegarde SQLite et interface Pygame.
"""

import pygame
import sys
import os

# Ajouter le répertoire parent au path pour les imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import WINDOW_WIDTH, WINDOW_HEIGHT
from controllers.game_controller import GameController
from controllers.menu_controller import MenuController


class SnakeGame:
    """Classe principale du jeu Snake."""

    def __init__(self):
        pygame.init()
        pygame.display.set_caption("Snake Game")

        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()

        # Contrôleurs
        self.menu_controller = MenuController(self.screen)
        self.game_controller = None

        # État de l'application
        self.state = 'menu'  # 'menu' ou 'game'
        self.running = True

    def start_new_game(self, snake_color: str):
        """Démarre une nouvelle partie."""
        self.game_controller = GameController(self.screen, snake_color)
        self.state = 'game'

    def load_game(self, save_data: dict):
        """Charge une partie sauvegardée."""
        snake_color = save_data['snake']['color']
        self.game_controller = GameController(self.screen, snake_color)
        self.game_controller.load_from_save(save_data)
        self.state = 'game'

    def return_to_menu(self):
        """Retourne au menu principal."""
        self.menu_controller.reset_to_main()
        self.state = 'menu'
        self.game_controller = None

    def run(self):
        """Boucle principale du jeu."""
        while self.running:
            if self.state == 'menu':
                self._run_menu_frame()
            elif self.state == 'game':
                self._run_game_frame()

            # Limiter à 60 FPS pour le menu
            if self.state == 'menu':
                self.clock.tick(60)

        pygame.quit()
        sys.exit()

    def _run_menu_frame(self):
        """Exécute une frame du menu."""
        result = self.menu_controller.run_frame()
        action = result.get('action')

        if action == 'quit':
            self.running = False
        elif action == 'new_game':
            self.start_new_game(result['color'])
        elif action == 'load_game':
            self.load_game(result['save_data'])

    def _run_game_frame(self):
        """Exécute une frame du jeu."""
        result = self.game_controller.run_frame()

        if result == 'quit':
            self.running = False
        elif result == 'menu':
            self.return_to_menu()


def main():
    """Point d'entrée du programme."""
    game = SnakeGame()
    game.run()


if __name__ == '__main__':
    main()
