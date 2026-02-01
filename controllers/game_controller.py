import pygame
from datetime import datetime
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models.snake import Snake
from models.food import Food
from models.game_state import GameState, GameStatus
from models.database import Database
from views.game_view import GameView


class GameController:
    """Contrôleur du jeu: logique, input et collisions."""

    def __init__(self, screen: pygame.Surface, snake_color: str):
        self.screen = screen
        self.snake = Snake(color=snake_color)
        self.food = Food()
        self.game_state = GameState()
        self.view = GameView(screen)
        self.database = Database()
        self.clock = pygame.time.Clock()

        # État de la sauvegarde
        self.save_confirmation = False
        self.save_confirmation_timer = 0
        self.last_save_name = ""

        # Spawn initial de la nourriture
        self.food.spawn(self.snake.body)

    def load_from_save(self, save_data: dict):
        """Charge une partie sauvegardée."""
        self.snake = Snake.from_dict(save_data['snake'])
        self.food = Food.from_dict(save_data['food'])
        self.game_state = GameState.from_dict(save_data['game_state'])

    def handle_input(self) -> str:
        """
        Gère les inputs clavier.
        Retourne: 'continue', 'menu', ou 'quit'
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'

            if event.type == pygame.KEYDOWN:
                # Gestion selon l'état du jeu
                if self.game_state.status == GameStatus.PLAYING:
                    return self._handle_playing_input(event)
                elif self.game_state.status == GameStatus.PAUSED:
                    return self._handle_pause_input(event)
                elif self.game_state.status == GameStatus.GAMEOVER:
                    return self._handle_gameover_input(event)

        return 'continue'

    def _handle_playing_input(self, event) -> str:
        """Gère les inputs en mode jeu."""
        if event.key == pygame.K_ESCAPE:
            self.game_state.pause()
        elif event.key == pygame.K_UP:
            self.snake.set_direction('UP')
        elif event.key == pygame.K_DOWN:
            self.snake.set_direction('DOWN')
        elif event.key == pygame.K_LEFT:
            self.snake.set_direction('LEFT')
        elif event.key == pygame.K_RIGHT:
            self.snake.set_direction('RIGHT')
        return 'continue'

    def _handle_pause_input(self, event) -> str:
        """Gère les inputs en mode pause."""
        if event.key == pygame.K_r or event.key == pygame.K_ESCAPE:
            self.game_state.resume()
        elif event.key == pygame.K_s:
            self._save_game()
        elif event.key == pygame.K_m:
            return 'menu'
        return 'continue'

    def _handle_gameover_input(self, event) -> str:
        """Gère les inputs en mode game over."""
        if event.key == pygame.K_RETURN:
            return 'menu'
        return 'continue'

    def _save_game(self):
        """Sauvegarde la partie actuelle."""
        # Générer le nom automatique
        now = datetime.now()
        save_name = f"Save_{now.strftime('%Y-%m-%d_%Hh%M')}"

        # Sauvegarder
        self.database.save_game(
            name=save_name,
            snake_data=self.snake.to_dict(),
            food_data=self.food.to_dict(),
            game_state_data=self.game_state.to_dict()
        )

        # Afficher confirmation
        self.save_confirmation = True
        self.save_confirmation_timer = pygame.time.get_ticks()
        self.last_save_name = save_name

    def update(self):
        """Met à jour la logique du jeu."""
        if self.game_state.status != GameStatus.PLAYING:
            return

        # Vérifier si le snake mange la nourriture
        will_grow = self.snake.head == self.food.position

        # Déplacer le snake
        self.snake.move(grow=will_grow)

        # Si le snake a mangé, ajouter les points et spawner nouvelle nourriture
        if will_grow:
            self.game_state.add_score(self.food.points)
            self.food.spawn(self.snake.body)

        # Vérifier les collisions
        if self.snake.check_wall_collision() or self.snake.check_self_collision():
            self.game_state.game_over()

    def render(self):
        """Effectue le rendu du jeu."""
        # Rendu de base
        self.view.render(self.snake, self.food, self.game_state)

        # Overlay selon l'état
        if self.game_state.status == GameStatus.PAUSED:
            self.view.draw_pause_menu()
        elif self.game_state.status == GameStatus.GAMEOVER:
            self.view.draw_game_over(self.game_state.score, self.game_state.level)

        # Confirmation de sauvegarde
        if self.save_confirmation:
            current_time = pygame.time.get_ticks()
            if current_time - self.save_confirmation_timer < 2000:  # 2 secondes
                self.view.draw_save_confirmation(self.last_save_name)
            else:
                self.save_confirmation = False

        pygame.display.flip()

    def run_frame(self) -> str:
        """
        Exécute une frame du jeu.
        Retourne: 'continue', 'menu', ou 'quit'
        """
        # Gérer les inputs
        result = self.handle_input()
        if result != 'continue':
            return result

        # Mettre à jour la logique
        self.update()

        # Rendu
        self.render()

        # Contrôle du framerate selon le niveau
        self.clock.tick(self.game_state.fps)

        return 'continue'
